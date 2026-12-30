# 成员 A 开发文档｜数据构建与检索模块

这份文档的目标：照着做，就能从 SQuAD 2.0 原始文件一路产出「无泄漏语料 + 评测集 + 可调用检索接口 + Recall@K 报告」，并直接交给成员 B 接入生成端。

对应分支：`member-a-data-retrieval` · 对应任务：issue #1 · 总流程见 [流程表.html](流程表.html) · 分工见 [任务分工.md](任务分工.md)。

## 一、范围与交付边界

① 负责流程表的阶段 1～3 与检索侧评测：评测集、纯正文语料、BM25（进阶向量）索引、Recall@K。
② 不负责调用语言模型 API 与三方案推理：API 是三种方案共有的生成端，统一由成员 B 实现；答案正确率、拒答率与引用核查也由 B 完成。
③ 与 B 的对接点只有两个：`data/*` 数据文件，以及 `retrieve(query, k)` 检索接口。
④ 最终交付：`data/questions.json`、`data/corpus.jsonl`、`data/gold_map.json`、`data/preparation_report.json`、`src/retrieval/*`、`results/retrieval_recall.md`。

### 1.1 三方案全景：API 在哪、A 在哪

原题要求对比的三种方案，是「同一个语言模型 API 在三种输入条件下的表现」，不是三种互不相干的检索器。以问题「这首歌是谁写的」为例：方案 A 让 API 凭自身记忆直接答，方案 B、C 则先把文档库里的相关段落找出来，连同编号一起交给同一个 API 作答。

| 方案 | 送进 API 的内容 | 检索来源 | 来源引用 | 由谁实现 |
|---|---|---|---|---|
| `A_direct` | 仅问题 | 无 | 无 | 成员 B 直接调用 API |
| `B_bm25` | 问题 + BM25 Top-K 正文片段（带编号） | 成员 A 的 `BM25Retriever` | 必须输出 `[P001]` | 检索来自 A，调用 API 由 B 完成 |
| `C_vector` | 问题 + 向量 Top-K 正文片段（带编号） | 成员 A 的向量检索（可选进阶） | 必须输出 `[P001]` | 检索来自 A，调用 API 由 B 完成 |

① 三方案共用同一个 API、同一个模型、同一组参数与同一套 Prompt 骨架，唯一变化是「给不给检索材料、给哪种检索材料」，这样比出的差异才能归因于检索本身。
② 所以 API 并没有被漏掉：它是三方案的共同生成端，由成员 B 在 `src/qa/run_schemes.py` 里统一调用；A 不用写 API 代码，但 A 的 `retrieve(query, k)` 是方案 B、C 喂给 API 的唯一材料来源。
③ A 给出的命中片段会按 `[P001] 正文…` 拼进用户 Prompt，API 据此生成答案并附来源编号；Recall@K 偏低时，方案 B、C 的答案正确率上限就被检索锁住了。

## 二、环境与数据准备

① Python 3.12 即可，本机可直接用 `D:\huanjing\envs\torchgpu\python.exe`。阶段 1～3 的 BM25 部分全部依赖标准库，不需要安装任何第三方包。
② 下载 SQuAD 2.0 训练集 `train-v2.0.json`（约 40 MB）：https://rajpurkar.github.io/SQuAD-explorer/dataset/train-v2.0.json ，放到 `data/raw/train-v2.0.json`。该目录已在 `.gitignore` 中，原始数据不进版本库。
③ 进阶的向量检索需要 `sentence-transformers`，模型权重下载较慢，建议先把 BM25 跑通并交付，再决定是否补做。

## 三、数据契约（与成员 B 共享）

所有字段以 `main` 分支的 `schema.py` 为准。任何一方需要改字段，先在 issue 里说明并同步到 `main`，不要单方面改。

| 文件 | 格式 | 字段 |
|---|---|---|
| `data/corpus.jsonl` | 每行一个 JSON 对象 | `id`（如 `P0001`）、`title`、`text`（只含正文） |
| `data/questions.json` | JSON 数组 | `id`、`question`、`answer`、`is_impossible`、`title`、`gold_ids` |
| `data/gold_map.json` | JSON 对象 | `question_id -> [gold 段编号]` |
| `data/preparation_report.json` | JSON 对象 | 语料/题目数量、有答与无答分布、`leakage_check` |

示例：

```json
{"id": "P0001", "title": "Beyonce", "text": "Beyonce Giselle Knowles-Carter was born in Houston, Texas..."}
```

检索接口签名固定为 `retrieve(query: str, k: int) -> list[RetrievalHit]`，其中 `RetrievalHit(chunk_id, score, text)` 的 `text` 必须与语料中该编号的正文逐字一致，因为成员 B 会直接把这段文本拼进 Prompt 并当作证据展示。

## 四、先弄清防泄漏：为什么语料只能放正文

先说实际后果：如果检索语料里混进了参考答案或问答对，检索器就能直接把答案"抄"进 Top-K，Recall@K 会接近 100%，成员 B 的答案正确率也会虚高。实验看起来漂亮，但答辩时只要抽查一条语料就会露馅，整份报告不能成立。

原理上，SQuAD 2.0 的每个 `paragraph` 下挂着一个 `context`（正文）和若干 `qas`（问题与答案）。语料只能取 `context`，绝不能把 `question` 或 `answers` 拼进去。`prepare.py` 用三道自动校验守住这条线：

① 语料正文集合必须等于原始文件里所有 `context` 的集合，不增不减。
② 任何一个 chunk 的 `text` 都不能等于某道题的问题文本。
③ 任何一个 chunk 的 `text` 都不能包含 `Question:` 或 `Answer:` 这类问答标记。

自动校验之外，再随机抽查 20 条语料用肉眼确认，把结果记进 `data/preparation_report.json`，报告里可以直接引用。

## 五、模块实现说明

### 5.1 `src/retrieval/prepare.py`

① `load_squad(raw_path)`：遍历 `data["data"]` 下的文章与段落，按 `context` 去重后分配稳定编号 `P0001`…，为每个 `qa` 生成一条 `Question`；`gold_ids` 取该 `qa` 所属段落的编号，因为 SQuAD 2.0 的答案就是该段原文中的一个跨度，证据段即所属段。同时返回原始 `context` 集合供防泄漏校验比对。

② `sample_subset(records, per_class, seed)`：按文章标题分组，再从打乱的文章列表里凑够有答案、无答案各 `per_class` 条。按文章分组抽样是为了避免同一篇文章的段落同时进入不同集合造成主题泄漏；固定 `seed` 保证两人复现实验时题目完全一致。

③ `verify_no_leakage(chunks, questions, raw_contexts)`：执行上一节的三道校验，返回统计报告，任一断言失败直接抛错中断。

④ `main()`：写出四个数据文件并打印报告。

运行命令：

```bash
python -m src.retrieval.prepare --per-class 150 --seed 42
```

预期输出示例（段落数量以实际下载文件为准）：

```json
{"chunks": 18523, "questions": 300, "answerable": 150, "unanswerable": 150, "leakage_check": "passed"}
```

### 5.2 `src/retrieval/bm25.py`

先说这个模块要解决什么：给定一个自然语言问题，从近两万个正文片段里把最可能含证据的 K 个排到前面。排得越准，后面成员 B 拿到的上下文就越干净，答案正确率和引用忠实度才有保障。

再看原理。BM25 用三件事给「问题与片段的相关性」打分，核心公式是：

```
score(D, Q) = Σ IDF(t) · TF(t,D) · (k1 + 1) / [ TF(t,D) + k1 · (1 - b + b · |D| / avgdl) ]
IDF(t) = ln(1 + (N - df(t) + 0.5) / (df(t) + 0.5))
```

① **词频饱和**：一个词在片段里出现 1 次和 10 次的相关性差别，远没有 0 次和 1 次大，所以 TF 用分母压住增长，避免长篇重复堆词的片段霸榜。
② **逆文档频率**：`beyonce` 这类只在少数片段出现的词，比 `the` 这类到处都有的词更有区分度，IDF 给罕见词更高权重；`+0.5` 的平滑避免某词只出现在单个片段时分母为零。
③ **长度归一化**：`|D| / avgdl` 是片段相对长度，`b=0.75` 用来抑制长段落单纯因为词多而占便宜。`k1=1.5` 控制词频饱和速度。

`BM25Retriever(chunks).retrieve(query, k)` 只对至少命中一个查询词的片段打分，按分数降序返回前 K 个 `RetrievalHit`。查询词由 `tokenize` 统一转小写并用 `\w+` 切分，与语料索引时的分词方式保持一致。

### 5.3 进阶：向量检索 `src/retrieval/vector.py`（可选）

BM25 只能匹配字面相同的词，遇到「歌手」问「singer」这类同义改写会漏召回。向量检索把问题和片段映射到同一语义空间，用余弦相似度补齐这一块。

① 用冻结的句向量模型（如 `all-MiniLM-L6-v2`）离线编码 `corpus.jsonl` 全部片段，保存 `results/cache/vec_index.npy` 与 `ids.json`，评测时直接读缓存，不重复编码。
② 查询时只编码当前问题一次，算余弦相似度取 Top-K。
③ 对外接口必须与 `BM25Retriever` 完全一致：`retrieve(query, k) -> list[RetrievalHit]`，`text` 同样取自语料原文。

建议顺序：BM25 + Recall@K 达标后再做向量检索，不要一上手就卡在模型下载上。

## 六、检索侧评测：Recall@K

Recall@K 衡量的是「gold 证据段是否进入检索结果前 K 条」，只对有答案题计算，因为无答案题没有 gold 段。这是成员 B 评测答案正确率的前置指标：如果 Recall@5 只有 50%，答案正确率再高也说明不了生成模型强，只能说明检索没给对材料。

下面的脚本可直接作为 `src/retrieval/evaluate_recall.py` 使用：

```python
import argparse
import json
import time
from pathlib import Path

from src.retrieval.bm25 import BM25Retriever, load_chunks


def run(retriever, questions, gold_map, ks):
    hits_by_question = {}
    latency = []
    for item in questions:
        if item["is_impossible"]:
            continue
        start = time.perf_counter()
        hits = retriever.retrieve(item["question"], max(ks))
        latency.append((time.perf_counter() - start) * 1000)
        hits_by_question[item["id"]] = [hit.chunk_id for hit in hits]
    answerable = [item for item in questions if not item["is_impossible"]]
    scores = {}
    for k in ks:
        hit_count = sum(
            1 for item in answerable
            if set(gold_map[item["id"]]) & set(hits_by_question[item["id"]][:k])
        )
        scores[f"Recall@{k}"] = round(hit_count / len(answerable), 4)
    scores["avg_latency_ms"] = round(sum(latency) / len(latency), 2)
    return scores, hits_by_question


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, nargs="+", default=[1, 3, 5, 10])
    args = parser.parse_args()
    chunks = load_chunks("data/corpus.jsonl")
    questions = json.loads(Path("data/questions.json").read_text(encoding="utf-8"))
    gold_map = json.loads(Path("data/gold_map.json").read_text(encoding="utf-8"))
    retriever = BM25Retriever(chunks)
    scores, hits = run(retriever, questions, gold_map, args.k)
    print(json.dumps(scores, ensure_ascii=False, indent=2))
```

把结果整理进 `results/retrieval_recall.md`，模板如下：

| 检索方式 | Recall@1 | Recall@3 | Recall@5 | Recall@10 | 平均耗时(ms) |
|---|---|---|---|---|---|
| BM25 | | | | | |
| 向量检索（可选） | | | | | |

再附 3～5 条漏召回案例：问题、gold 段编号、实际召回的前 5 个编号、漏召回原因（同义改写 / 多跳 / 关键词稀疏）。

## 七、与成员 B 对接

① A 交付 `data/*` 与 `src/retrieval/*` 后，B 在 `src/qa/run_schemes.py` 中导入 `load_chunks` 和 `BM25Retriever`（以及可选的向量检索器），用 `retrieve(question, k)` 得到 Top-K。
② B 按 `[P001] 正文…` 的格式把召回片段拼进 Prompt，方案 B 用 BM25、方案 C 用向量检索；`k` 与评测 Recall@K 时的 K 保持一致，确保两边口径统一。
③ 合并顺序：A 先把数据与检索模块合入 `main`，B 再合入推理与评测；PR 由对方复核防泄漏报告和接口一致性。

## 八、验收清单

- [ ] ① `data/raw/train-v2.0.json` 已下载，未提交进 Git。
- [ ] ② `data/preparation_report.json` 中 `leakage_check` 为 `passed`，人工抽查 20 条语料无问题或答案混入。
- [ ] ③ 有答案与无答案题各约 150 条，且同一文章未跨集合。
- [ ] ④ `BM25Retriever.retrieve(query, k)` 返回 `RetrievalHit`，`text` 与 `corpus.jsonl` 中对应编号的正文逐字一致。
- [ ] ⑤ `results/retrieval_recall.md` 给出 Recall@1/3/5/10、平均耗时与漏召回案例。
- [ ] ⑥ 改动已提交到 `member-a-data-retrieval` 并推送，提 PR 合并到 `main`。

## 九、常见坑

① SQuAD 2.0 的无答案题 `is_impossible` 为 `true`、`answers` 为空列表，这是正常数据，不要当成解析错误丢弃；拒答率评测正需要它们。
② 同一段 `context` 常挂着多个 `qa`，语料必须按 `context` 去重后再编号，否则 `P0001` 会重复出现，IDF 统计和引用编号都会乱。
③ 查询词在语料中一个都没命中时，`retrieve` 返回空列表，此时方案 B 的输入会退化成方案 A；在报告里如实记录这类查询的占比即可，不要强行塞无关片段。
④ 不要在 `corpus.jsonl` 里附加「题型」「难度」等从 `qa` 得来的字段，语料越纯粹，防泄漏论证越干净。
