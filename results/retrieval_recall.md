# 检索侧评测：Recall@K

评测对象为成员 A 交付的纯正文语料与两个检索器，指标口径为「有答案题的 gold 证据段是否进入检索结果前 K 条」，无答案题不参与 Recall 计算。

## 实验设置

① 语料：`data/corpus.jsonl`，由 SQuAD 2.0 `train-v2.0.json` 的 `context` 去重后编号，共 19029 段，不含任何问题、答案或问答标记；`data/preparation_report.json` 中 `leakage_check` 为 `passed`，另含 20 条人工抽查记录。
② 题目：`data/questions.json`，按文章标题分组抽样，有答案 150 条、无答案 150 条，同一文章不跨有答/无答集合，固定 `seed=42`。
③ BM25：`k1=1.5`、`b=0.75`，`tokenize` 统一小写并按 `\w+` 切分；实现见 `src/retrieval/bm25.py`。
④ 向量检索：冻结句向量模型 `sentence-transformers/all-MiniLM-L6-v2`（384 维，L2 归一化后点积即余弦相似度），全量语料离线编码并缓存到 `results/cache/vec_index.npy` 与 `ids.json`；实现见 `src/retrieval/vector.py`。
⑤ 运行环境：`D:\huanjing\envs\torchgpu\python.exe`（Python 3.12.13、torch 2.5.1+cu121、CUDA 可用、sentence-transformers 4.1.0、transformers 4.51.3）。

## 结果

| 检索方式 | Recall@1 | Recall@3 | Recall@5 | Recall@10 | 平均耗时(ms) |
|---|---|---|---|---|---|
| BM25 | 0.6533 | 0.7933 | 0.8067 | 0.8533 | 51.66 |
| 向量检索 | 0.6133 | 0.7867 | 0.8467 | 0.8733 | 6.95 |

① 两类检索器在 150 条有答案题上的空召回率均为 0.0（每题至少命中一个查询词 / 都返回了 Top-K）。
② BM25 在前 1、3 条上更高，SQuAD 2.0 的问题与证据段通常共享专名和数字，精确词项匹配优势明显。
③ 向量检索在 Recall@5、Recall@10 上反超，且其单次查询平均耗时约 7 ms，明显低于纯 Python 实现的 BM25（约 52 ms）；向量索引已缓存，查询时只编码当前问题一次。
④ 建议成员 B 在方案 B、C 中统一取 `k=5` 或 `k=10` 并与评测口径保持一致；两者漏召回集合并不完全重合，后续也可观察混合召回的上限。

## 漏召回案例（Top-10 均未命中 gold 段）

| 检索方式 | 问题 | gold 段 | 实际召回前 5 段 | 漏召回原因 |
|---|---|---|---|---|
| BM25 | What time of the day did the quake happen? | P0356 | P0397, P0408, P7830, P2704, P3185 | 关键词稀疏与缩写：问题用 `quake`，gold 段写 `2008 Sichuan earthquake ... occurred at 02:28:01 PM`，而 `time`、`day` 在大量地震段落中高频出现，把 gold 挤出前 10 |
| BM25 | Who do abmigrating birds return with? | P5175 | P5141, P5145, P17370, P17363, P17337 | 词形变化无归一化：问题是 `abmigrating`，gold 段是名词 `abmigration`，BM25 无词干还原，字面零命中，退化为用 `birds`、`return` 等泛词排序 |
| BM25 | Whom did the Nizam ally with in the late 18th century? | P15908 | P4125, P4094, P15693, P4214, P1895 | 隐含指代与时间对齐：gold 段以 `In 1769 ... In response to regular threats ...` 叙述结盟对象，未出现 `ally`、`late 18th century`，需要由年份与背景关系推断 |
| 向量检索 | When was the early Heian? | P13764 | P11348, P11347, P3755, P9204, P10215 | 同主题段落密集：Top-1 的 P11348 已写明平安时代始于 794 年，语义更泛化而排名更高；gold 段侧重 `early Heian period, the late 8th and early 9th centuries` 与桓武天皇，被同主题段落稀释 |
| 向量检索 | What year did the oil crash? | P2146 | P5473, P18312, P5497, P7687, P15751 | 语义歧义与上下文缺失：问题未指明哪次油价暴跌，Top-1 为 `mid-1980s ... oil prices fell`，而 gold 段讲 2008 年俄克拉荷马城受经济衰退影响，短句向量难以锁定年份 |

## 复现命令

```bash
python -m src.retrieval.prepare --per-class 150 --seed 42
python -m src.retrieval.evaluate_recall --vector
```
