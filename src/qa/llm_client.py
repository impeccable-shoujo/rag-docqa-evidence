"""OpenAI 兼容的 LLM 客户端：超时重试、逐条记录延迟 / token / 成本。

密钥只从环境变量或本地 .env 读取（.env 已在 .gitignore 中），不写进代码与仓库。
"""

import os
import sys
import time
from pathlib import Path

from openai import OpenAI

ENV_PATH = Path(".env")


def load_env(path=ENV_PATH):
    """极简 .env 读取：KEY=VALUE，不覆盖已存在的环境变量。"""
    p = Path(path)
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def _usage_field(usage, name):
    if usage is None:
        return 0
    val = getattr(usage, name, None)
    if val is None and hasattr(usage, "model_extra") and usage.model_extra:
        val = usage.model_extra.get(name)
    if val is None and isinstance(usage, dict):
        val = usage.get(name)
    return int(val or 0)


def _cache_hit_tokens(usage):
    """缓存命中 token：DeepSeek 原生返回 prompt_cache_hit_tokens，百炼返回 prompt_tokens_details.cached_tokens。"""
    hit = _usage_field(usage, "prompt_cache_hit_tokens")
    if hit:
        return hit
    details = getattr(usage, "prompt_tokens_details", None)
    if details is None and hasattr(usage, "model_extra") and usage.model_extra:
        details = usage.model_extra.get("prompt_tokens_details")
    if details is None and isinstance(usage, dict):
        details = usage.get("prompt_tokens_details")
    if details is None:
        return 0
    if isinstance(details, dict):
        return int(details.get("cached_tokens") or 0)
    return int(getattr(details, "cached_tokens", 0) or 0)


def compute_cost(prompt_tokens, completion_tokens, cache_hit_tokens, pricing):
    hit = max(0, min(cache_hit_tokens, prompt_tokens))
    miss = max(0, prompt_tokens - hit)
    cost = (
        hit / 1_000_000 * pricing["input_cache_hit"]
        + miss / 1_000_000 * pricing["input_cache_miss"]
        + completion_tokens / 1_000_000 * pricing["output"]
    )
    return round(cost, 8)


class ContentFilterError(RuntimeError):
    """输入/输出触发平台内容审核（HTTP 400），重试无意义，交由上层按统一规则兜底。"""


def is_content_filter_error(exc):
    msg = str(exc).lower()
    if "inappropriate content" in msg or "data_inspection_failed" in msg or "datainspectionfailed" in msg:
        return True
    return "content_filter" in msg or "content filter" in msg


class LLMClient:
    def __init__(self, config, env=None, api_key=None):
        env = os.environ if env is None else env
        key = api_key or env.get("OPENAI_API_KEY") or env.get("DEEPSEEK_API_KEY")
        if not key:
            raise RuntimeError(
                "未找到 API Key：请在项目根目录创建 .env 并填写 OPENAI_API_KEY（参考 .env.example）"
            )
        self.config = config
        self.model = config["model"]
        self.pricing = config["pricing"]
        self.max_retries = int(config.get("max_retries", 3))
        self.timeout_s = float(config.get("timeout_s", 60))
        base_url = (env.get("OPENAI_BASE_URL") or config.get("base_url") or "").strip() or None
        self.base_url = base_url
        self.client = OpenAI(
            api_key=key, base_url=base_url, timeout=self.timeout_s, max_retries=0
        )

    def chat(self, messages):
        kwargs = dict(
            model=self.model,
            messages=messages,
            temperature=float(self.config["temperature"]),
            top_p=float(self.config.get("top_p", 1.0)),
            max_tokens=int(self.config["max_tokens"]),
        )
        extra_body = self.config.get("extra_body")
        if extra_body:
            kwargs["extra_body"] = extra_body

        last_err = None
        for attempt in range(self.max_retries + 1):
            t0 = time.perf_counter()
            try:
                resp = self.client.chat.completions.create(**kwargs)
                latency_ms = (time.perf_counter() - t0) * 1000
                content = (resp.choices[0].message.content or "").strip()
                if not content:
                    raise ValueError("模型返回空内容")
                usage = getattr(resp, "usage", None)
                prompt_tokens = _usage_field(usage, "prompt_tokens")
                completion_tokens = _usage_field(usage, "completion_tokens")
                cache_hit = _cache_hit_tokens(usage)
                return {
                    "content": content,
                    "latency_ms": latency_ms,
                    "prompt_tokens": prompt_tokens,
                    "completion_tokens": completion_tokens,
                    "cache_hit_tokens": cache_hit,
                    "cost": compute_cost(
                        prompt_tokens, completion_tokens, cache_hit, self.pricing
                    ),
                }
            except Exception as exc:  # 网络抖动 / 限流 / 空响应统一重试
                if is_content_filter_error(exc):
                    # 平台内容审核拦截属于确定性失败，重试无意义
                    raise ContentFilterError(str(exc)) from exc
                last_err = exc
                if attempt < self.max_retries:
                    time.sleep(min(2 ** attempt, 8))
        raise RuntimeError(f"调用 LLM 失败（重试 {self.max_retries} 次后）：{last_err}")

    def ping(self):
        return self.chat(
            [
                {"role": "system", "content": "你是问答助手，回答尽量简短。"},
                {"role": "user", "content": "中国的首都是哪里？只回答城市名。"},
            ]
        )


def main():
    import json

    load_env()
    config = json.loads(Path("config.json").read_text(encoding="utf-8"))
    client = LLMClient(config)
    print(f"model={client.model} base_url={client.base_url}")
    out = client.ping()
    print(json.dumps(out, ensure_ascii=False, indent=2))
    print("API 连通性正常")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[error] {exc}", file=sys.stderr)
        sys.exit(1)
