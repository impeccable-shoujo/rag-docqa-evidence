"""无密钥冒烟测试：本地起一个 OpenAI 兼容的假模型服务，把 run_schemes → evaluate 整条链路跑通。

真实实验把 OPENAI_BASE_URL / OPENAI_API_KEY 指向真服务即可，代码路径完全一致。
用法（在仓库根目录）：python tests/test_mock_pipeline.py
"""

import json
import os
import re
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from schema import QAResult  # noqa: E402
from src.qa.prompts import CITATION_RE, build_messages, is_refusal_answer, parse_answer  # noqa: E402
from src.qa.evaluate import exact_match, normalize_answer, token_f1, SCHEME_LABEL  # noqa: E402


class MockHandler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # 静音
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        user_msg = body["messages"][-1]["content"]
        assert "【问题】" in user_msg and "【资料】" in user_msg, "Prompt 骨架不一致"
        if "（空）" in user_msg:
            content = "无法回答"
        else:
            ids = CITATION_RE.findall(user_msg)
            # 用问题长度做确定性分流，覆盖「作答 / 拒答」两条路径
            content = "无法回答" if not ids or len(user_msg) % 3 == 0 else f"Paris [{ids[0]}]"
        prompt_tokens = len(user_msg) // 4 + 40
        payload = {
            "id": "chatcmpl-mock",
            "object": "chat.completion",
            "created": 0,
            "model": body.get("model", "mock"),
            "choices": [
                {
                    "index": 0,
                    "message": {"role": "assistant", "content": content},
                    "finish_reason": "stop",
                }
            ],
            "usage": {
                "prompt_tokens": prompt_tokens,
                "completion_tokens": 5,
                "total_tokens": prompt_tokens + 5,
                "prompt_cache_hit_tokens": 0,
            },
        }
        data = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def unit_checks():
    assert normalize_answer("The Eiffel Tower!") == "eiffel tower"
    assert exact_match("Paris", " paris.") == 1.0
    assert token_f1("the cat sat", "cat sat down") > 0.7
    assert is_refusal_answer("无法回答") and is_refusal_answer("无法回答。") and is_refusal_answer("Unanswerable")
    assert not is_refusal_answer("Paris")
    ans, cited, refusal = parse_answer("Paris [P001][P003]")
    assert ans == "Paris" and cited == ["P001", "P003"] and not refusal
    ans, cited, refusal = parse_answer("无法回答 [P001]")
    assert refusal and cited == [], "拒答时引用应清空"
    assert set(SCHEME_LABEL) == {"A_direct", "B_bm25", "C_vector"}
    print("[ok] 工具函数单元检查")


def main():
    unit_checks()
    server = ThreadingHTTPServer(("127.0.0.1", 0), MockHandler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    env = dict(os.environ, OPENAI_API_KEY="mock-key", OPENAI_BASE_URL=f"http://127.0.0.1:{port}/v1")
    out_dir = ROOT / "results" / "_mock"

    def run(*args):
        proc = subprocess.run(
            [sys.executable, "-m", *args], cwd=ROOT, env=env, capture_output=True, text=True
        )
        print(proc.stdout[-1500:])
        if proc.returncode != 0:
            print(proc.stderr[-3000:], file=sys.stderr)
            raise SystemExit(f"命令失败：{args}")
        return proc.stdout

    run("src.qa.run_schemes", "--limit", "12", "--schemes", "A_direct,B_bm25",
        "--out", str(out_dir / "results.jsonl"),
        "--trace", str(out_dir / "trace.jsonl"), "--workers", "4")
    rows = [json.loads(l) for l in (out_dir / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(rows) == 24, f"期望 12 题×2 方案=24 条，实际 {len(rows)}"
    assert {r["scheme"] for r in rows} == {"A_direct", "B_bm25"}, "缺省应只有 A/B（C 未就绪时跳过）"
    for r in rows:
        QAResult(**r)  # 字段严格符合 schema
    assert all(r["cost"] > 0 for r in rows), "成本未折算"
    assert all(r["latency_ms"] > 0 for r in rows)
    print("[ok] run_schemes 产出符合 schema，24 条")

    run("src.qa.evaluate", "--results", str(out_dir / "results.jsonl"),
        "--trace", str(out_dir / "trace.jsonl"), "--out-dir", str(out_dir))
    metrics = json.loads((out_dir / "metrics.json").read_text(encoding="utf-8"))
    assert len(metrics["metrics"]) == 2
    m = metrics["metrics"][0]
    assert 0 <= m["em"] <= 1 and 0 <= m["correct_refusal_rate"] <= 1 and m["total_cost"] > 0
    for name in ("metrics.md", "citation_check.csv", "citation_check.md", "error_cases.md", "figures/scheme_compare.png"):
        assert (out_dir / name).exists(), f"缺少产物 {name}"
    b = next(x for x in metrics["metrics"] if x["scheme"] == "B_bm25")
    assert b["citation"]["answered_total"] > 0 and b["citation"]["citation_format_rate"] > 0
    print("[ok] evaluate 产物齐全：metrics.md / metrics.json / citation_check.csv / error_cases.md / scheme_compare.png")
    print("\n全部通过：run_schemes → evaluate 链路在 mock 模型下可运行。")
    server.shutdown()


if __name__ == "__main__":
    main()
