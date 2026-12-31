# 成员 B｜生成、评测与展示

本目录负责三方案的生成、指标评测与演示，与成员 A 通过 `schema.py`、`retrieve(query, k)` 以及共享契约 `docs/引用核查契约.md`（A 提供的 `src/retrieval/citation_sampling.py`、`src/retrieval/evidence_excerpt.py`）对接。

## 文件

| 文件 | 作用 |
|---|---|
| `prompts.py` | 三方案共用 Prompt 骨架；上下文打包采用成员 A 的权威实现（issue #5 契约 §7）：`format_context(hits, max_chars, max_chunk_chars=800, guarantee_k=True)` → 5 元组（逐段截断至 ≤800、按后续段最小长度动态预留预算、保证保留 K 段；`guarantee_k=False` 走旧档位整段丢弃），`build_messages_with_stats`（5 元组）/ `build_messages`（3 元组）；回答/引用/拒答解析 |
| `llm_client.py` | OpenAI 兼容客户端：超时重试、延迟与 token 记录、按配置单价折算成本、识别内容审核 400（`ContentFilterError`）；`python -m src.qa.llm_client` 做连通性自检 |
| `run_schemes.py` | 三方案推理：A 仅问题，B 走 BM25，C 走向量；支持 `--k / --max-context-chars / --max-chunk-chars（别名 --per-chunk-chars）/ --context-packing {truncate,legacy}` 覆写档位；写 `results.jsonl` 与 `trace.jsonl`（契约字段 `context_ids / dropped_ids / truncated_ids / context_chars / context_budget_chars / truncated_chars / context_packing`，另含 `used_context_chars / context_budget_exceeded / content_filter`）；含内容审核兜底 |
| `evaluate.py` | EM/F1、正确拒答率、引用指标、时延成本、档位对比、图表、核查表（模板/标注解耦 + 契约四层分层抽样 + 人工列保留）、错例汇总 |

## 运行

```bash
python -m pip install -r requirements.txt
cp .env.example .env          # 填 OPENAI_API_KEY；config.json 已锁定模型、参数与主档位
python -m src.retrieval.prepare --per-class 150 --seed 42   # 成员 A 的数据准备
python -m src.qa.llm_client   # 先测通 API
python -m src.qa.run_schemes  # 300 题 × 3 方案（主档位 K=8 / 9000 / 每段 800 / truncate）→ results/results.jsonl
python -m src.qa.evaluate     # 写 metrics.md/json / 图表 / 88 条核查表 / 错例 / 档位对比
python -m demo.app --question "When did Beyonce start becoming popular?"
python tests/test_mock_pipeline.py   # 无密钥时用本地假模型验证全链路
```

对照档位（不覆盖主档位）：

```bash
# 契约对照档位 1：K=5 / 9000（分离"提高上限"的影响）
python -m src.qa.run_schemes --k 5 --max-chunk-chars 800 --max-context-chars 9000 \
  --out results/tier_k5_9000/results.jsonl --trace results/tier_k5_9000/trace.jsonl
python -m src.qa.evaluate --results results/tier_k5_9000/results.jsonl \
  --trace results/tier_k5_9000/trace.jsonl --out-dir results/tier_k5_9000 --skip-citation-check

# 契约对照档位 2：K=10 / 9000（取满 Recall@10）
python -m src.qa.run_schemes --k 10 --max-chunk-chars 800 --max-context-chars 9000 \
  --out results/tier_k10_9000/results.jsonl --trace results/tier_k10_9000/trace.jsonl
python -m src.qa.evaluate --results results/tier_k10_9000/results.jsonl \
  --trace results/tier_k10_9000/trace.jsonl --out-dir results/tier_k10_9000 --skip-citation-check

# 补充对照：K=5 / 6000 新打包（与旧档位同 K 同上限，只换打包方式）
python -m src.qa.run_schemes --k 5 --max-chunk-chars 800 --max-context-chars 6000 \
  --out results/tier_k5_6000/results.jsonl --trace results/tier_k5_6000/trace.jsonl
python -m src.qa.evaluate --results results/tier_k5_6000/results.jsonl \
  --trace results/tier_k5_6000/trace.jsonl --out-dir results/tier_k5_6000 --skip-citation-check

# 旧档位 K=5 / 6000 基准回归（legacy 抽样，精确复现原 40 条人工核查样本）
python -m src.qa.evaluate --results results/baseline_k5_6000/results.jsonl \
  --trace results/baseline_k5_6000/trace.jsonl --out-dir results/baseline_k5_6000 \
  --sampling legacy --sample-size 40
```

C 方案依赖成员 A 的 `src/retrieval/vector.py`（`VectorRetriever`）与已缓存的 `results/cache/vec_index.npy`；未就绪时 `run_schemes` 会跳过 C 并给出提示，其余照常运行。若网络受限，加载句向量模型时可加 `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1` 直接走本地缓存。

## 锁定的变量（`config.json`）

- 生成模型 `deepseek-v4.1-flash-1214`（阿里云百炼，`extra_body={"enable_thinking": false}` 关闭思考模式），`temperature=0`、`top_p=1`、`max_tokens=128`；
- **主档位（契约推荐）**：检索条数 `k=8`、上下文上限 `max_context_chars=9000`、每段截断上限 `max_chunk_chars=800`（兼容旧键 `per_chunk_chars`）；打包规则 `context_packing=truncate`（成员 A `prompts.format_context` 权威实现）：每段截断至 ≤800 字符，逐段分配时把后续各段实际长度作为预留预算（动态预留），**保证 K 段全部保留**（`len(context_ids) == K` 恒成立）；因每段硬截 800，实测上下文平均字符 K=5 为 3303/3304（最大 4004）、K=8 为 5293（最大 6407）、K=10 为 6625（最大 7911），6000/9000 上限均不触发二次截断；`context_packing=legacy` 复现旧档位整段丢弃；
- 旧档位 `K=5 / 6000 / 整段丢弃` 归档在 `results/baseline_k5_6000/`；对照档位 `results/tier_k5_6000/`、`results/tier_k5_9000/`、`results/tier_k10_9000/`；
- 三方案唯一差别是【资料】块：A 为「（空）」，B/C 为 Top-K 带编号片段；system 规则与 user 模板完全一致；三方案同步使用同一组 K 与 `max_context_chars`。

## 指标口径

- **答案正确率**：仅在有答案题上计算，SQuAD 官方归一化（小写、去标点、去冠词、压缩空白）后的 EM / token F1；拒答按答错计。
- **无答案题正确拒答率**：无答案题中被统一拒答规则判为拒答的比例。
- **总正确率**：（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数。
- **拒答判定**：清洗后的答案以「无法回答 / 无法作答」开头，或整句等于常见拒答短语；拒答样本的引用编号不计入引用指标。
- **引用质量**：带引用作答比例、引用编号落在**实际进入上下文的片段**内的比例、引用命中 gold 证据段比例（自动初筛）。
- **人工核查（两列严格分离，契约 §3）**：
  - `human_supported`（是 / 部分 / 否）只评价所引片段原文是否支撑模型答案；
  - `answer_verdict`（可作答 / 应拒答 / 强答但引文支持 / 正确拒答）独立评价这道题应不应该作答，不重复计分；`强答但引文支持` 必须对应 `human_supported=是`；
  - `cited_evidence_excerpt` 为 B 侧命中句窗口（关键句用『』标出）；`evidence_sentence` 为成员 A `extract_evidence_excerpt` 生成的证据句窗口（` || ` 连接 ≤3 段），两列并存供交叉复核；
  - `tier` 标注所属分层（`是_B_bm25` / `是_C_vector` / `否_B_bm25` / `否_C_vector`）。
- **核查表文件**：`citation_check_template.csv` 只含自动列（空人工列）；`citation_check.csv` 为按主键 `(question_id, scheme)` 合并保留人工列的汇总，`check_id` 按层稳定排序重新编号 `C001`–`C088`（重跑幂等）；重跑评测不清空/不覆盖非空人工列，已标注但不在新抽样中的行原样保留。
- **抽样（契约 §2）**：默认 `citation_check_sampling=stratified`，88 条 = 四层各 22 条（`citation_check_per_tier=22`），`seed=42`，`src/retrieval/citation_sampling.py::plan_stratified_sample` 执行，旧档位 37 个独立 `question_id` 优先保留（本次重跑主档 K=8 下 35/37，2 题三方案均拒答，详见 `docs/实验报告.md` §4/§6）；`--sampling legacy` 复现旧档位 40 条全池抽样。
- **时延**：单次 API 调用墙钟耗时（含重试间隔）。**成本**：按 `config.json` 单价折算人民币，缓存命中按返回的 `prompt_tokens_details.cached_tokens` 计，缺省按未命中。
- **内容审核兜底**：若 B/C 的上下文触发平台内容审核（HTTP 400），逐段定位违规片段并剔除，用排名更靠后的检索结果顺位补足到 K 段后重试；仍失败（或 A 仅问题本身被拦）记为系统拒答，`trace.content_filter` 登记。

## 对接备注（给成员 A）

- 已接入 A 的最终交付（分支 `member-a-citation-k-tuning` commit `fc6cd35`）：`src/qa/prompts.py` 直接采用 A 的 `format_context / build_messages_with_stats / build_messages` 实现；`docs/引用核查契约.md`、`src/retrieval/citation_sampling.py`、`src/retrieval/evidence_excerpt.py`、`src/retrieval/tune_context_budget.py`、`results/k_budget_grid.md`、`src/retrieval/README.md`、`results/citation_check_k5_6000.csv` 与 A 分支逐字节一致；`run_schemes.py` 在 A 版本基础上保留 B 的内容审核兜底（`_chat_with_fallback`）与 trace 扩展字段（`k / max_context_chars / max_chunk_chars / used_context_chars / context_budget_exceeded / content_filter`）。
- 接入后已用 A 的实现**重跑 4 个档位（主档 K=8/9000 + K=5/6000、K=5/9000、K=10/9000，3600 次调用）并重新完成 88 条人工核查**；结果与上一版 B 变体的差异、以及"契约硬截 800 且未回填剩余预算导致段尾丢失"的建议已写入 `docs/实验报告.md` §3/§6。
- 合并 PR 时 `config.json` / `src/qa/prompts.py` / `src/qa/run_schemes.py` / `results/citation_check.csv` 取本分支版本。
- 旧档位 `results/baseline_k5_6000/` 的 40 条核查表已与 `results/citation_check_k5_6000.csv` 对齐（含 `answer_verdict` 与 `evidence_sentence`），`--sampling legacy --sample-size 40` 连续两次重跑 0 丢失/0 覆盖。
- `prepare.py` 对无答案题也填了 `gold_ids`（契约要求为空列表），当前不参与评估，但建议对齐；
- 片段编号 `P0001…P9999` 为 4 位、超过 10000 为 5 位（`P10000`），`prompts.py` 已兼容 3–5 位数字。
