# 基于检索增强生成的文档问答与证据引用系统研究

人工智能实战1 课程项目。目标是从文档库中检索证据并回答问题，重点检验检索能否提高答案正确率，以及资料不足时能否正确拒答。全程不训练生成模型，只对比三种调用方式。

## 课题原始要求

① 数据预处理：从 SQuAD 2.0 抽取小规模子集，保留有答案与无答案样本；检索语料只收录文档正文，不混入标准答案或问答对。
② 模型设计与实现：对比「直接调用语言模型 API」「BM25 检索后调用 API」「向量检索后调用 API」三种方案；后两种要求答案附带来源片段编号；统一生成模型、检索条数与上下文长度。
③ 训练与评估：评估证据召回率 Recall@K、答案正确率、无答案题正确拒答率；抽样检查引用是否真正支持答案；记录响应时间与 API 调用成本。

详细流程见 [docs/流程表.html](docs/流程表.html)，两人任务拆分见 [docs/任务分工.md](docs/任务分工.md)。

## 分支与分工

| 分支 | 负责人 | 负责范围 |
|---|---|---|
| `main` | 共同 | 共享契约、文档、最终合并结果 |
| `member-a-data-retrieval` | 成员 A | 数据子集、纯正文语料、BM25/向量索引、Recall@K |
| `member-b-generation-eval` | 成员 B | 变量锁定、LLM 调用、三方案推理、指标评测、演示与报告 |

## 共享接口契约

`schema.py` 定义两人对接的数据格式，任何一方改动结构都必须先同步到 `main`。

① 语料 `data/corpus.jsonl`：`CorpusChunk(id, title, text)`，其中 `id` 为稳定编号如 `P001`，`text` 只含正文。
② 评测集 `data/questions.json`：`Question(id, question, answer, is_impossible, title, gold_ids)`。
③ 检索接口：`retrieve(query: str, k: int) -> list[RetrievalHit]`，`RetrievalHit(chunk_id, score, text)`。
④ 推理结果 `results/results.jsonl`：`QAResult(question_id, scheme, answer, cited_ids, is_refusal, latency_ms, prompt_tokens, completion_tokens, cost)`。

## 协作方式

① 各自在自己的分支上开发，不要直接改对方分支或 `main`。
② 接口字段以 `schema.py` 为准；需要新增字段时先在 `main` 提 issue 说明。
③ 完成一个可运行里程碑后提 PR 合并到 `main`，由另一人复核防泄漏与变量一致性。
④ 密钥只放本地环境变量 `.env`（已加入 `.gitignore`），严禁提交到仓库。

## 本地运行

```bash
python -m pip install -r requirements.txt
cp .env.example .env
python -m src.retrieval.prepare
python -m src.qa.run_schemes
python -m src.qa.evaluate
```
