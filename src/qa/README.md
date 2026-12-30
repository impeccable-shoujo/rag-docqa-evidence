# 成员 B｜生成、评测与展示

本目录负责三方案的生成、指标评测与演示，与成员 A 只通过 `schema.py` 和 `retrieve(query, k)` 对接。

## 文件

| 文件 | 作用 |
|---|---|
| `prompts.py` | 三方案共用 Prompt 骨架、上下文截断、回答/引用/拒答解析 |
| `llm_client.py` | OpenAI 兼容客户端：超时重试、延迟与 token 记录、按配置单价折算成本；`python -m src.qa.llm_client` 做连通性自检 |
| `run_schemes.py` | 三方案推理：A 仅问题，B 走 BM25，C 走向量；写 `results/results.jsonl` 与 `results/trace.jsonl` |
| `evaluate.py` | EM/F1、无答案题正确拒答率、引用指标、时延成本、图表、引用核查表、错例汇总 |

## 运行

```bash
python -m pip install -r requirements.txt
cp .env.example .env          # 填 OPENAI_API_KEY；config.json 已锁定模型与参数
python -m src.retrieval.prepare --per-class 150 --seed 42   # 成员 A 的数据准备
python -m src.qa.llm_client   # 先测通 API
python -m src.qa.run_schemes  # 300 题 × 最多 3 方案，写 results/results.jsonl
python -m src.qa.evaluate     # 写 results/metrics.md / metrics.json / 图表 / 核查表 / 错例
python -m demo.app --question "When did Beyonce start becoming popular?"
python tests/test_mock_pipeline.py   # 无密钥时用本地假模型验证全链路
```

C 方案依赖成员 A 的 `src/retrieval/vector.py`（`VectorRetriever`）；未就绪时 `run_schemes` 会跳过 C 并给出提示，其余照常运行。

## 锁定的变量（`config.json`）

- 生成模型 `deepseek-v4.1-flash-1214`（阿里云百炼，`extra_body={"enable_thinking": false}` 关闭思考模式），`temperature=0`、`top_p=1`、`max_tokens=128`；
- 检索条数 `k=5`（与 A 的 Recall@5 口径一致；K 增大时 BM25 0.807、向量 0.847），上下文上限 `max_context_chars=6000`（按排名整段丢弃放不下的片段）；
- 三方案唯一差别是【资料】块：A 为「（空）」，B/C 为 Top-K 带编号片段；system 规则与 user 模板完全一致。

## 指标口径

- **答案正确率**：仅在有答案题上计算，SQuAD 官方归一化（小写、去标点、去冠词、压缩空白）后的 EM / token F1；拒答按答错计。
- **无答案题正确拒答率**：无答案题中被统一拒答规则判为拒答的比例。
- **总正确率**：（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数。
- **拒答判定**：清洗后的答案以「无法回答 / 无法作答」开头，或整句等于常见拒答短语；拒答样本的引用编号不计入引用指标。
- **引用质量**：带引用作答比例、引用编号落在检索片段内的比例、引用命中 gold 证据段比例（自动初筛）；人工核查表见 `results/citation_check.csv` 的 `human_supported` / `human_note` 两列。
- **时延**：单次 API 调用墙钟耗时（含重试间隔）。**成本**：按 `config.json` 单价折算人民币，缓存命中按返回的 `prompt_cache_hit_tokens` 计，缺省按未命中。

## 已知对接备注（给成员 A）

- `prepare.py` 对无答案题也填了 `gold_ids`（契约要求为空列表），当前不参与评估，但建议对齐；
- 片段编号 `P0001…P9999` 为 4 位、超过 10000 为 5 位（`P10000`），`prompts.py` 已兼容 3–5 位数字。
