# 检索消融实验 · 20261126-043810

- 语料：`csc5051-guide-v1`（367 段，173237 字符）
- 题集：`eval/dev_questions.json`（18 题，其中可答 17 题）
- top-k = 5，每题重复 3 次取均值
- 指标只统计可答题；`calls` 是每题检索调用次数，作为延迟预算的代理指标。

## 主表

| 配置 | Recall@k | Hit@k | MRR@k | nDCG@k | 平均延迟 (ms) | p95 (ms) | 调用次数 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 Classic RAG | 0.941 | 0.941 | 0.779 | 0.821 | 0.23 | 0.43 | 1.00 |
| V1 +Query Planner | 0.941 | 0.941 | 0.708 | 0.767 | 0.44 | 0.85 | 2.28 |
| V2 +Retriever Ensemble | 0.941 | 0.941 | 0.661 | 0.731 | 1.58 | 2.69 | 4.56 |

## 相邻配置的增量

| 对比 | ΔRecall | ΔHit | ΔMRR | ΔnDCG | Δ延迟 (ms) | Δ调用 |
| --- | --- | --- | --- | --- | --- | --- |
| V0 → V1 | 0.000 | 0.000 | -0.072 | -0.054 | 0.21 | 1.28 |
| V1 → V2 | 0.000 | 0.000 | -0.047 | -0.036 | 1.14 | 2.28 |

## 逐题结果

### V0 Classic RAG

| 题号 | 类型 | 语言 | 必需段落 | 检索到 | Recall | 是否完整 | 调用 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dev-01 | single | en | P022 | P022,P023,P024,P355,P364 | 1.00 | ✅ | 1 |
| dev-02 | multi_aspect_same_passage | en | P022 | P022,P282,P026,P331,P364 | 1.00 | ✅ | 1 |
| dev-03 | multi_passage | en | P022,P023 | P023,P022,P355,P291,P024 | 1.00 | ✅ | 1 |
| dev-04 | multi_aspect_same_passage | en | P025 | P025,P357,P353,P028,P027 | 1.00 | ✅ | 1 |
| dev-05 | single | en | P023 | P023,P001,P313,P079,P353 | 1.00 | ✅ | 1 |
| dev-06 | single | en | P023 | P023,P056,P011,P266,P112 | 1.00 | ✅ | 1 |
| dev-07 | multi_aspect_same_passage | en | P210 | P351,P002,P356,P210,P157 | 1.00 | ✅ | 1 |
| dev-08 | single | en | P210 | P210,P291,P010,P351,P361 | 1.00 | ✅ | 1 |
| dev-09 | single | en | P209 | P172,P209,P208,P221,P010 | 1.00 | ✅ | 1 |
| dev-10 | multi_passage | en | P025,P026 | P031,P023,P362,P050,P254 | 0.00 | ❌ | 1 |
| dev-11 | single | en | P027 | P027,P360,P012,P355,P022 | 1.00 | ✅ | 1 |
| dev-12 | single | en | P360 | P027,P360,P364,P026,P356 | 1.00 | ✅ | 1 |
| dev-13 | single | en | P354 | P015,P354,P027,P355,P356 | 1.00 | ✅ | 1 |
| dev-14 | single | en | P345 | P061,P345,P352,P043,P059 | 1.00 | ✅ | 1 |
| dev-15 | unanswerable | en | — | P027,P332,P330,P319,P365 | — | — | 1 |
| dev-16 | multi_aspect_same_passage | zh | P022 | P022,P024,P023,P355,P359 | 1.00 | ✅ | 1 |
| dev-17 | multi_aspect_same_passage | zh | P025 | P025,P357,P353,P338,P063 | 1.00 | ✅ | 1 |
| dev-18 | single | zh | P210 | P210,P206,P211,P070,P208 | 1.00 | ✅ | 1 |

### V1 +Query Planner

| 题号 | 类型 | 语言 | 必需段落 | 检索到 | Recall | 是否完整 | 调用 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dev-01 | single | en | P022 | P022,P023,P024,P355,P364 | 1.00 | ✅ | 1 |
| dev-02 | multi_aspect_same_passage | en | P022 | P282,P331,P022,P026,P023 | 1.00 | ✅ | 3 |
| dev-03 | multi_passage | en | P022,P023 | P022,P023,P355,P024,P291 | 1.00 | ✅ | 3 |
| dev-04 | multi_aspect_same_passage | en | P025 | P025,P255,P357,P027,P353 | 1.00 | ✅ | 3 |
| dev-05 | single | en | P023 | P023,P313,P353,P001,P024 | 1.00 | ✅ | 4 |
| dev-06 | single | en | P023 | P023,P266,P056,P112,P270 | 1.00 | ✅ | 3 |
| dev-07 | multi_aspect_same_passage | en | P210 | P274,P351,P002,P356,P210 | 1.00 | ✅ | 3 |
| dev-08 | single | en | P210 | P210,P291,P010,P351,P361 | 1.00 | ✅ | 1 |
| dev-09 | single | en | P209 | P172,P209,P208,P221,P010 | 1.00 | ✅ | 1 |
| dev-10 | multi_passage | en | P025,P026 | P031,P050,P223,P361,P020 | 0.00 | ❌ | 3 |
| dev-11 | single | en | P027 | P027,P355,P022,P360,P012 | 1.00 | ✅ | 3 |
| dev-12 | single | en | P360 | P027,P360,P364,P026,P356 | 1.00 | ✅ | 1 |
| dev-13 | single | en | P354 | P015,P354,P027,P355,P356 | 1.00 | ✅ | 1 |
| dev-14 | single | en | P345 | P061,P345,P352,P043,P059 | 1.00 | ✅ | 1 |
| dev-15 | unanswerable | en | — | P027,P332,P330,P319,P365 | — | — | 1 |
| dev-16 | multi_aspect_same_passage | zh | P022 | P022,P024,P023,P355,P359 | 1.00 | ✅ | 3 |
| dev-17 | multi_aspect_same_passage | zh | P025 | P025,P357,P353,P338,P063 | 1.00 | ✅ | 3 |
| dev-18 | single | zh | P210 | P206,P210,P211,P208,P085 | 1.00 | ✅ | 3 |

### V2 +Retriever Ensemble

| 题号 | 类型 | 语言 | 必需段落 | 检索到 | Recall | 是否完整 | 调用 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dev-01 | single | en | P022 | P022,P023,P024,P355,P364 | 1.00 | ✅ | 2 |
| dev-02 | multi_aspect_same_passage | en | P022 | P331,P022,P026,P282,P364 | 1.00 | ✅ | 6 |
| dev-03 | multi_passage | en | P022,P023 | P022,P023,P355,P363,P024 | 1.00 | ✅ | 6 |
| dev-04 | multi_aspect_same_passage | en | P025 | P255,P353,P025,P357,P027 | 1.00 | ✅ | 6 |
| dev-05 | single | en | P023 | P105,P237,P363,P364,P023 | 1.00 | ✅ | 8 |
| dev-06 | single | en | P023 | P023,P266,P267,P184,P056 | 1.00 | ✅ | 6 |
| dev-07 | multi_aspect_same_passage | en | P210 | P309,P351,P002,P356,P210 | 1.00 | ✅ | 6 |
| dev-08 | single | en | P210 | P210,P291,P010,P351,P361 | 1.00 | ✅ | 2 |
| dev-09 | single | en | P209 | P172,P209,P208,P221,P010 | 1.00 | ✅ | 2 |
| dev-10 | multi_passage | en | P025,P026 | P031,P084,P363,P050,P223 | 0.00 | ❌ | 6 |
| dev-11 | single | en | P027 | P027,P360,P355,P022,P012 | 1.00 | ✅ | 6 |
| dev-12 | single | en | P360 | P027,P360,P364,P026,P356 | 1.00 | ✅ | 2 |
| dev-13 | single | en | P354 | P015,P354,P355,P027,P356 | 1.00 | ✅ | 2 |
| dev-14 | single | en | P345 | P345,P061,P043,P059,P352 | 1.00 | ✅ | 2 |
| dev-15 | unanswerable | en | — | P365,P027,P332,P330,P319 | — | — | 2 |
| dev-16 | multi_aspect_same_passage | zh | P022 | P022,P355,P023,P359,P058 | 1.00 | ✅ | 6 |
| dev-17 | multi_aspect_same_passage | zh | P025 | P025,P357,P063,P353,P028 | 1.00 | ✅ | 6 |
| dev-18 | single | zh | P210 | P206,P210,P211,P208,P085 | 1.00 | ✅ | 6 |

## 按题型

| 配置 | 题型 | 题数 | Recall | Hit | 平均调用 |
| --- | --- | --- | --- | --- | --- |
| V0 | multi_aspect_same_passage | 5 | 1.000 | 1.000 | 1.00 |
| V0 | multi_passage | 2 | 0.500 | 0.500 | 1.00 |
| V0 | single | 10 | 1.000 | 1.000 | 1.00 |
| V0 | unanswerable | 1 | — | — | 1.00 |
| V1 | multi_aspect_same_passage | 5 | 1.000 | 1.000 | 3.00 |
| V1 | multi_passage | 2 | 0.500 | 0.500 | 3.00 |
| V1 | single | 10 | 1.000 | 1.000 | 1.90 |
| V1 | unanswerable | 1 | — | — | 1.00 |
| V2 | multi_aspect_same_passage | 5 | 1.000 | 1.000 | 6.00 |
| V2 | multi_passage | 2 | 0.500 | 0.500 | 6.00 |
| V2 | single | 10 | 1.000 | 1.000 | 3.80 |
| V2 | unanswerable | 1 | — | — | 2.00 |

