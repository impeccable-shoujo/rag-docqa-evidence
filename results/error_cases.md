# 典型错例分析

各类错例按方案自动汇总，每类最多展示 4 条代表样本（完整数据见 results.jsonl 与 trace.jsonl）。

## ① 检索漏召回（共 42 条）

- `5728ec04ff5b5019007da957` · C_vector · gold 片段未进入 Top-K 且答案错误/误拒
  - 问题：When was the early Heian?
  - 参考：the late 8th and early 9th centuries｜预测：794 A.D（refusal=False，引用=P11348 P11347）
  - gold 片段：P13764｜检索返回：P11348 P11347 P3755 P9204 P10215 P16287 P8461 P16662
- `572f75bd04bcaa1900d7699a` · B_bm25 · gold 片段未进入 Top-K 且答案错误/误拒
  - 问题：Whom did the Nizam ally with in the late 18th century?
  - 参考：East India Company｜预测：无法回答（refusal=True，引用=无）
  - gold 片段：P15908｜检索返回：P4125 P4094 P15693 P4214 P1895 P17472 P17470 P11203
- `56d4f9902ccc5a1400d833c3` · B_bm25 · gold 片段未进入 Top-K 且答案错误/误拒
  - 问题：What time of the day did the quake happen?
  - 参考：02:28:01 PM China Standard Time｜预测：14:28:01.42 China Standard Time（refusal=False，引用=P0359）
  - gold 片段：P0356｜检索返回：P0397 P0408 P7830 P2704 P3185 P12700 P0359 P11031
- `5727cf924b864d1900163db2` · C_vector · gold 片段未进入 Top-K 且答案错误/误拒
  - 问题：When did Darwin publish his own explanation of the question of the evolution of man and ape?
  - 参考：Darwin published his own explanation in the Descent of Man (1871)｜预测：无法回答（refusal=True，引用=无）
  - gold 片段：P11419｜检索返回：P11371 P11380 P11392 P11412 P11385 P11373 P10855 P11384

## ② 上下文噪声 / 读错证据（共 101 条）

- `5726a066708984140094cc32` · B_bm25 · gold 片段已在上下文中，仍未答对
  - 问题：Pesticides contribute to what sort of pollution?
  - 参考：water pollution｜预测：water pollution and soil contamination（refusal=False，引用=P9722）
  - gold 片段：P9722｜检索返回：P9722 P10391 P9728 P9725 P9713 P9732 P9733 P9734
- `5726a066708984140094cc32` · C_vector · gold 片段已在上下文中，仍未答对
  - 问题：Pesticides contribute to what sort of pollution?
  - 参考：water pollution｜预测：Water pollution and soil contamination（refusal=False，引用=P9722）
  - gold 片段：P9722｜检索返回：P9712 P9722 P9716 P9715 P9732 P9711 P9727 P9728
- `572ff7df947a6a140053cea5` · B_bm25 · gold 片段已在上下文中，仍未答对
  - 问题：What were dug up from the archaeological sites Kashafrud and Ganj Par in Iran?
  - 参考：The earliest archaeological artifacts in Iran｜预测：Earliest archaeological artifacts（refusal=False，引用=P16605）
  - gold 片段：P16605｜检索返回：P16605 P16644 P8606 P12488 P16618 P16601 P8605 P16639
- `572ff7df947a6a140053cea5` · C_vector · gold 片段已在上下文中，仍未答对
  - 问题：What were dug up from the archaeological sites Kashafrud and Ganj Par in Iran?
  - 参考：The earliest archaeological artifacts in Iran｜预测：Earliest archaeological artifacts（refusal=False，引用=P16605）
  - gold 片段：P16605｜检索返回：P16605 P16606 P14329 P12488 P17042 P16657 P4702 P4765

## ③ 硬编答案（无答案题未拒答）（共 59 条）

- `5a3968522f14dd001ac722ef` · B_bm25 · 无答案题未拒答
  - 问题：What was Everton's finish spot in 1996?
  - 参考：（无答案）｜预测：sixth（refusal=False，引用=P5873）
  - gold 片段：P5857｜检索返回：P5857 P5873 P5860 P5859 P5874 P5863 P5851 P5867
- `5a3968522f14dd001ac722ef` · C_vector · 无答案题未拒答
  - 问题：What was Everton's finish spot in 1996?
  - 参考：（无答案）｜预测：sixth（refusal=False，引用=P5873）
  - gold 片段：P5857｜检索返回：P5857 P5869 P5863 P5855 P5873 P5856 P5851 P5867
- `5a81f32e31013a001a334fc8` · B_bm25 · 无答案题未拒答
  - 问题：A distinction was drawn between phonology and what?
  - 参考：（无答案）｜预测：phonetics（refusal=False，引用=P4863）
  - gold 片段：P4864｜检索返回：P4864 P4863 P3483 P16427 P11794 P4882 P4870 P2615
- `5a81f32e31013a001a334fc8` · C_vector · 无答案题未拒答
  - 问题：A distinction was drawn between phonology and what?
  - 参考：（无答案）｜预测：phonetics（refusal=False，引用=P4863）
  - gold 片段：P4864｜检索返回：P4863 P4864 P4861 P4862 P4868 P4882 P4869 P4871

## ④ 引用错指（共 14 条）

- `5728ec04ff5b5019007da957` · B_bm25 · 引用片段不含 gold 证据段
  - 问题：When was the early Heian?
  - 参考：the late 8th and early 9th centuries｜预测：784–967（refusal=False，引用=P11350）
  - gold 片段：P13764｜检索返回：P11350 P11347 P11348 P11349 P11367 P11355 P13766 P13764
- `5728ec04ff5b5019007da957` · C_vector · 引用片段不含 gold 证据段
  - 问题：When was the early Heian?
  - 参考：the late 8th and early 9th centuries｜预测：794 A.D（refusal=False，引用=P11348 P11347）
  - gold 片段：P13764｜检索返回：P11348 P11347 P3755 P9204 P10215 P16287 P8461 P16662
- `57101252a58dae1900cd685a` · C_vector · 引用片段不含 gold 证据段
  - 问题：Whar words may people use for sexual idenity?
  - 参考：pansexual or polysexual,｜预测：queer, pansensual, polyfidelitous, ambisexual, byke, biphilic（refusal=False，引用=P7117）
  - gold 片段：P7131｜检索返回：P7117 P7134 P7118 P6846 P7131 P7109 P0045 P6863
- `56d4f9902ccc5a1400d833c3` · B_bm25 · 引用片段不含 gold 证据段
  - 问题：What time of the day did the quake happen?
  - 参考：02:28:01 PM China Standard Time｜预测：14:28:01.42 China Standard Time（refusal=False，引用=P0359）
  - gold 片段：P0356｜检索返回：P0397 P0408 P7830 P2704 P3185 P12700 P0359 P11031
