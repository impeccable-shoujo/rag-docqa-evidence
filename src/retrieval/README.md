# 成员 A｜数据与检索

本分支负责流程表的阶段 1～3 与检索侧 Recall@K，与成员 B 通过 `schema.py` 对接。

① 下载 SQuAD 2.0 的 `train-v2.0.json`，放到 `data/raw/train-v2.0.json`（该目录已忽略，不提交大文件）。
② 运行 `python -m src.retrieval.prepare --per-class 150`，生成 `corpus.jsonl`、`questions.json`、`gold_map.json` 与含防泄漏自检、20 条抽查记录的 `preparation_report.json`。
③ 运行 `python -m src.retrieval.evaluate_recall`，计算 BM25 的 Recall@K 并输出漏召回案例到 `results/cache/recall_details.json`。
④ 进阶向量检索：`python -m src.retrieval.evaluate_recall --vector`，使用 `all-MiniLM-L6-v2` 编码语料并缓存到 `results/cache/vec_index.npy`，`VectorRetriever` 的 `retrieve(query, k)` 与 `BM25Retriever` 接口一致。
⑤ `evidence_excerpt.py` 提供 `extract_evidence_excerpt` / `extract_evidence_window`，从引用片段抽取命中模型答案的原文句窗口，供引用核查表独立复核备注；`citation_sampling.py` 提供四层定额抽样与旧题保留逻辑。
⑥ `tune_context_budget.py` 离线跑 K 与上下文上限网格，产出 `results/k_budget_grid.md`；契约与档位推荐见 `docs/引用核查契约.md`。

```bash
python -m src.retrieval.prepare --per-class 150 --seed 42
python -m src.retrieval.evaluate_recall --vector
python -m src.retrieval.tune_context_budget
```
