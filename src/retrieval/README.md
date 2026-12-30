# 成员 A｜数据与检索

本分支负责流程表的阶段 1～3 与检索侧 Recall@K，与成员 B 通过 `schema.py` 对接。

① 下载 SQuAD 2.0 的 `train-v2.0.json`，放到 `data/raw/train-v2.0.json`（该目录已忽略，不提交大文件）。
② 运行 `python -m src.retrieval.prepare --per-class 150`，生成 `corpus.jsonl`、`questions.json`、`gold_map.json` 与防泄漏自检报告。
③ 在 `src/retrieval/bm25.py` 基础上实现 `results/retrieval_recall.md`，计算 BM25 的 Recall@K 并列出漏召回案例。
④ 有余力再实现 `src/retrieval/vector.py`，保持 `retrieve(query, k)` 接口与 BM25 一致，向量只编码一次并缓存。

```bash
python -m src.retrieval.prepare --per-class 150
```
