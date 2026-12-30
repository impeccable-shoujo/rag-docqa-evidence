# 成员 B｜生成、评测与展示

本分支负责流程表的阶段 0、4～6，与成员 A 通过 `schema.py` 和 `retrieve(query, k)` 接口对接。

① 锁定生成模型、temperature=0、K、上下文上限与单价，写入 `config.json`；把密钥放进本地 `.env`，不要提交。
② 基于 `src/qa/prompts.py` 与 `src/qa/llm_client.py` 编写 `src/qa/run_schemes.py`，依次跑 A_direct、B_bm25、C_vector，输出 `results/results.jsonl`。
③ 用 `src/qa/evaluate.py` 汇总答案正确率、正确拒答率、引用率、平均耗时与 API 成本；Recall@K 由成员 A 的检索侧评测提供。
④ 抽样 30～50 条人工核查引用是否真正支持答案，形成引用核查表，并归纳典型错例。
⑤ 制作对照图表与 `demo/` 演示入口，整理实验报告。

```bash
python -m src.qa.evaluate --results results/results.jsonl --questions data/questions.json
```
