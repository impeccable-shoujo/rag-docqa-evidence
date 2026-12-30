# 成员 B｜生成、评测与展示

本目录负责三方案的生成、指标评测与演示，与成员 A 只通过 `schema.py` 和 `retrieve(query, k)` 对接。

## 文件

| 文件 | 作用 |
|---|---|
| `prompts.py` | 三方案共用 Prompt 骨架；上下文打包 `pack_context`（按段截断 + 保证保留 K 段 + 余量按排名回填）；回答/引用/拒答解析 |
| `llm_client.py` | OpenAI 兼容客户端：超时重试、延迟与 token 记录、按配置单价折算成本、识别内容审核 400（`ContentFilterError`）；`python -m src.qa.llm_client` 做连通性自检 |
| `run_schemes.py` | 三方案推理：A 仅问题，B 走 BM25，C 走向量；支持 `--k / --max-context-chars / --per-chunk-chars` 覆写档位；写 `results.jsonl` 与 `trace.jsonl`（含 `context_ids / dropped_ids / truncated_ids / context_chars / used_context_chars`）；含内容审核兜底 |
| `evaluate.py` | EM/F1、正确拒答率、引用指标、时延成本、档位对比、图表、核查表（模板/标注解耦 + 分层抽样 + 人工列保留）、错例汇总 |

## 运行

```bash
python -m pip install -r requirements.txt
cp .env.example .env          # 填 OPENAI_API_KEY；config.json 已锁定模型、参数与主档位
python -m src.retrieval.prepare --per-class 150 --seed 42   # 成员 A 的数据准备
python -m src.qa.llm_client   # 先测通 API
python -m src.qa.run_schemes  # 300 题 × 3 方案（默认主档位 K=10 / 9000）→ results/results.jsonl
python -m src.qa.evaluate     # 写 metrics.md/json / 图表 / 96 条核查表 / 错例 / 档位对比
python -m demo.app --question "When did Beyonce start becoming popular?"
python tests/test_mock_pipeline.py   # 无密钥时用本地假模型验证全链路
```

对照档位（不覆盖主档位）：

```bash
python -m src.qa.run_schemes --k 8 --max-context-chars 9000 \
  --out results/tier_k8_9000/results.jsonl --trace results/tier_k8_9000/trace.jsonl
python -m src.qa.evaluate --results results/tier_k8_9000/results.jsonl \
  --trace results/tier_k8_9000/trace.jsonl --out-dir results/tier_k8_9000 --skip-citation-check

# 旧档位 K=5 / 6000 基准回归（legacy 抽样，精确复现原 40 条人工核查样本）
python -m src.qa.evaluate --results results/baseline_k5_6000/results.jsonl \
  --trace results/baseline_k5_6000/trace.jsonl --out-dir results/baseline_k5_6000 \
  --sampling legacy --sample-size 40
```

C 方案依赖成员 A 的 `src/retrieval/vector.py`（`VectorRetriever`）与已缓存的 `results/cache/vec_index.npy`；未就绪时 `run_schemes` 会跳过 C 并给出提示，其余照常运行。

## 锁定的变量（`config.json`）

- 生成模型 `deepseek-v4.1-flash-1214`（阿里云百炼，`extra_body={"enable_thinking": false}` 关闭思考模式），`temperature=0`、`top_p=1`、`max_tokens=128`；
- 主档位：检索条数 `k=10`、上下文上限 `max_context_chars=9000`、每段截断上限 `per_chunk_chars=800`；打包规则 `truncate_per_chunk_keep_all`：先把每段截到 800 字符，若总预算有剩余按排名优先回填被截断片段，仍超预算再按水量分配；**K 段全部保留**（`len(context_ids) == K` 恒成立）；
- 旧档位 `K=5 / 6000 / 整段丢弃` 归档在 `results/baseline_k5_6000/`，对照档位 `results/tier_k5_6000/`、`results/tier_k8_9000/`；
- 三方案唯一差别是【资料】块：A 为「（空）」，B/C 为 Top-K 带编号片段；system 规则与 user 模板完全一致；三方案同步使用同一组 K 与 `max_context_chars`。

## 指标口径

- **答案正确率**：仅在有答案题上计算，SQuAD 官方归一化（小写、去标点、去冠词、压缩空白）后的 EM / token F1；拒答按答错计。
- **无答案题正确拒答率**：无答案题中被统一拒答规则判为拒答的比例。
- **总正确率**：（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数。
- **拒答判定**：清洗后的答案以「无法回答 / 无法作答」开头，或整句等于常见拒答短语；拒答样本的引用编号不计入引用指标。
- **引用质量**：带引用作答比例、引用编号落在**实际进入上下文的片段**内的比例、引用命中 gold 证据段比例（自动初筛）。
- **人工核查（两列严格分离）**：
  - `human_supported`（是 / 部分 / 否）只评价所引片段原文是否支撑模型答案；
  - `answer_verdict`（可作答 / 应拒答 / 强答但引文支持）独立评价这道题应不应该作答，不重复计分；
  - `cited_evidence_excerpt` 为命中句窗口（关键句用『』标出），核查表单独即可复核 `human_note`。
- **核查表文件**：`citation_check_template.csv` 只含自动列（空人工列）；`citation_check.csv` 为按主键 `(check_id, question_id, scheme)` 合并保留人工列的汇总；重跑评测不清空/不覆盖非空人工列，已标注但不在新抽样中的行原样保留。
- **抽样**：默认 `citation_check_sampling=stratified`，按 `answerable ∈ {是, 否} × scheme ∈ {B_bm25, C_vector}` 四层定额（默认 32/32/16/16 = 96 条，`seed=42`）；`--sampling legacy` 复现旧档位 40 条全池抽样。
- **时延**：单次 API 调用墙钟耗时（含重试间隔）。**成本**：按 `config.json` 单价折算人民币，缓存命中按返回的 `prompt_tokens_details.cached_tokens` 计，缺省按未命中。
- **内容审核兜底**：若 B/C 的上下文触发平台内容审核（HTTP 400），逐段定位违规片段并剔除，用排名更靠后的检索结果顺位补足到 K 段后重试；仍失败（或 A 仅问题本身被拦）记为系统拒答，`trace.content_filter` 登记。

## 对接备注（给成员 A）

- `evidence_excerpt`：`evaluate.py` 的 `extract_excerpt` 会优先尝试调用 `src/retrieval/evidence_excerpt.py`（候补函数名 `extract_evidence_window / evidence_window / extract_window`，多种签名）；A 交付后如签名不兼容，仅需改 `_try_a_extract` 的适配分支；当前未交付时使用本地 `evidence_window`（关键句 + 前后扩展 ≤760 字符）。
- `prepare.py` 对无答案题也填了 `gold_ids`（契约要求为空列表），当前不参与评估，但建议对齐；
- 片段编号 `P0001…P9999` 为 4 位、超过 10000 为 5 位（`P10000`），`prompts.py` 已兼容 3–5 位数字。
