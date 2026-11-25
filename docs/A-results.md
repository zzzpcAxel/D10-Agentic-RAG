# A 侧结果说明 · 语料、检索基线与消融初测

- 分支：`feat/a-corpus-baseline`（本地，基于 `origin/main`）
- 语料：`csc5051-guide-v1`
- 结果文件：`eval/results/20261126-045951.{json,md}`、`eval/results/latest.md`
- 时点：2026-11-26（Asia/Shanghai）

本文档说明 A 负责的三件事做到了什么程度：**语料固定**、**检索基线**、**交给 B/C 的证据接口**；以及本轮修复了什么、还剩什么没解决。

---

## 0. 结论摘要

| 项目 | 结果 |
| --- | --- |
| 语料 | 课程指南，367 段 / 173,237 字符，快照 sha256 `e94d9637…`，页面修订 "updated Nov. 13th, 2026" |
| 可回查性 | **367 / 367** 段能在冻结快照中定位到原文，章节锚点 0 缺失 |
| 基线 V0 Recall@5 | **0.971**（改前 0.941） |
| 基线 V0 MRR@5 | **0.902**（改前 0.779） |
| 基线开销 | 每题 1 次检索调用，平均 0.14 ms，p95 0.20 ms |
| 本轮修复 | 索引卫生（文档标题重复入索引）+ 查询侧同义词扩展，逐题命中不变差、排序质量全面提升 |
| 未解决 | `dev-10` 的必需段落 `P025` 仍进不了前 5（`P026` 已从第 21 名升到第 1 名），原因已定位 |

一句话：**基线可用，四条 A 侧交付物齐全；剩一个跨段题的召回缺口，已定位到融合策略，不在检索器本身。**

---

## 1. 交付物

| 文件 | 用途 | 谁用 |
| --- | --- | --- |
| `corpus/v1/passages.jsonl`、`manifest.json`、`corpus/CURRENT` | 版本化语料与逐段哈希 | 全员 |
| `corpus/sources.json`、`corpus/raw/final-project.html` | 来源、抓取时间、发布修订、快照哈希 | 全员 |
| `rag/` | 三个检索器、规则 planner、RRF/覆盖融合、V0–V2 三配置 | B 接生成、C 跑消融 |
| `scripts/build_corpus.py --verify` | 证明语料没漂（重建并比对哈希） | 全员 |
| `scripts/verify_passages.py` | 证明段落能回查原文（哈希/连续子串/锚点/偏移） | C 抽查 |
| `scripts/export_handoff.py` | 把一道题的一次真实检索打包给 B | B |
| `scripts/export_batch.py` | 小批可回查段落（带偏移与"被哪些题用到"） | B、C |
| `scripts/run_experiments.py` | 跑消融、出四项检索指标 | C |
| `scripts/probe_source.py` | 候选语料探针（选语料用） | 组内决策 |
| `handoff/dev-03-v0.{json,md}` | 一道正式开发题的实跑交接包 | B、C |
| `handoff/batch-a.{jsonl,md}` | 11 段小批交接 | B、C |
| `handoff/passage_trace.{json,md}` | 367 段回查记录 | C |
| `docs/A-corpus-candidates.md` | 四源探针对比与投票选项 | 组内决策 |
| `docs/A-handoff.md` | 交接契约、字段说明、复现 | B、C |

---

## 2. 语料

| 项 | 值 |
| --- | --- |
| 来源 | `https://nlp-course-cuhksz.github.io/final-project.html` |
| 页面修订 | `updated Nov. 13th, 2026` |
| 快照 | `corpus/raw/final-project.html`，401,831 字节，sha256 `e94d9637…` |
| 抓取时点 | 2026-11-25（UTC） |
| 切段参数 | `max_chars=700`、`min_chars=140`、逐段哈希 |
| 规模 | 367 段，173,237 字符，均长 472，14 个章节锚点 |

版本固定是**可机械验证**的，不是承诺：

```bash
python -B -m scripts.build_corpus --verify
# [ok] csc5051-guide-v1: 367 passages match manifest (173237 chars)
```

改版后的处理规则：切 `csc5051-guide-v2` 到 `corpus/v2/`，**不就地改 v1**。旧结果因此永远可复现。

---

## 3. 方法与配置

三组配置**只差一个模块开关**，相邻两组的差值才可归因：

| 配置 | 组成 | 检索调用/题 |
| --- | --- | --- |
| **V0 Classic RAG** | 整句检索一次，BM25，`top_k=5` | 1.00 |
| **V1 +Query Planner** | 规则拆题 → 每子查询检索 → 覆盖融合 | 2.28 |
| **V2 +Retriever Ensemble** | 拆题 → BM25 + char-3gram → 加权 RRF | 4.56 |

指标口径（`scripts/run_experiments.py`）：

- **Recall@k**：必需段落中进了前 k 的比例；
- **Hit@k**：必需段落**全部**进前 k 的题占比；
- **MRR@k**：第一个必需段落排名的倒数（衡量"答案排在第几"）；
- **nDCG@k**：带位置折扣的排序质量；
- **calls**：每题检索调用次数，作延迟预算代理。

只统计可答题（17/18）。`latency` 是纯检索耗时，**不含索引构建、不含生成**——端到端延迟要等 B 接上模型才算得出。

---

## 4. 结果

### 4.1 主表（`eval/results/20261126-045951.md`）

| 配置 | Recall@5 | Hit@5 | MRR@5 | nDCG@5 | 平均延迟 (ms) | p95 (ms) | 调用 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 Classic RAG | 0.971 | 0.941 | 0.902 | 0.904 | 0.14 | 0.20 | 1.00 |
| V1 +Query Planner | 0.971 | 0.941 | 0.775 | 0.818 | 0.30 | 0.45 | 2.28 |
| V2 +Retriever Ensemble | 0.971 | 0.941 | 0.740 | 0.792 | 1.31 | 2.17 | 4.56 |

### 4.2 与修复前对照

| 指标 | 修复前 V0 | 修复后 V0 | 变化 |
| --- | --- | --- | --- |
| Recall@5 | 0.941 | **0.971** | +0.030 |
| MRR@5 | 0.779 | **0.902** | +0.123 |
| nDCG@5 | 0.821 | **0.904** | +0.083 |

V1 的 MRR 从 0.708 → 0.775，V2 从 0.661 → 0.740。三组同时改善，**没有一组是靠牺牲另一组换来的**。

### 4.3 一个要写进报告的事实

**V1/V2 的 Recall 与 V0 持平，但 MRR/nDCG 更低。** 也就是说：增加拆题和检索器集成，在这套语料上没有提升召回，反而把正确答案往后排了一些。这是消融实验的真实起点，不应掩盖——报告里应把它作为"模块未带来增益"的观测，而不是调参调到好看为止。

---

## 5. 本轮修复了什么

### 5.1 索引卫生：文档标题不该进每条索引

**问题**：367 段的 `section` 路径全部以 `Final Project Guide & Challenge Tracks` 开头。这段 37 字符的文档标题被拼进每一条 `index_text`，于是 `final` / `project` / `guide` 在**全库每一段**都出现——IDF 归零、每篇文档长度被虚增（索引均长 638.5，正文只有 472）。

**后果**：一个恰好含查询动词的无关段落，能压过真正回答问题的段落。

**改动**：`Passage.index_text` 改用 `heading_topic`（去掉与全库共享的标题段），标题只在**确为全库共享**时才剥离，否则保留（`rag/corpus.py: common_root_title`）。

**效果**：`P025`（报告要求）在子查询中的排名 **7 → 3**；V0 的 MRR 0.779 → 0.902。

### 5.2 查询扩展：`published` 与 `Code on GitHub` 之间没有桥

**问题**：题目问 "where must the code be published"，原文写的是 "Code on GitHub"。"publish" 与 "github" 词面零重叠，BM25 无从匹配。

**改动**：加了一张 5 条的英文同义词表（`rag/text.py: EN_SYNONYMS`），查询侧**只增不改**：

```
publish → public / release / github
contain → include / list / cover
due     → deadline / submission
deliver → deliverable(s)
compare → baseline / ablation
```

**效果**：`P026` 排名 **21 → 1**，`dev-10` 的 Recall 从 0.00 提到 0.50。

> **这是手工表，不是模型。** 它覆盖课程词汇，属于已记录的限制（与既有的中英术语表同一机制）。删掉其中四条会立刻让 V2 在 `dev-07` 退步（MRR 0.740 → 0.711），说明它们贡献的是稳定的排序收益，但也意味着**换语料就必须重做这张表**，而正确解是语义检索。

---

## 6. 消融发现：融合策略的覆盖率 vs 排序质量

`coverage_fuse` 会给每个子查询保留席位。本轮把"每组席位"参数化（`reserve_per_group`），在开发题上扫了一遍：

| per_group | V1 Recall | V1 Hit | V1 MRR | V2 Hit | V2 MRR |
| --- | --- | --- | --- | --- | --- |
| **1（采用）** | 0.971 | 0.941 | **0.775** | 0.941 | **0.740** |
| 2 | 0.971 | 0.941 | 0.765 | 0.941 | 0.706 |
| 3 | **1.000** | **1.000** | 0.765 | **1.000** | 0.701 |

`per_group=3` 能把 Hit 拉满，但看穿了就不该选：两个子查询各占 3 个席位已经超过 `top_k=5`，融合分数实际失效，退化成"把两个子查询的 top-3 拼起来"。那是**按指标挑参数**，不是改进方法。

所以默认保持 1，把这个权衡作为消融结论记录：**覆盖率与排序质量在此语料上确实存在张力，加席位换召回会赔上 MRR。**

---

## 7. 仍未解决的缺口：`dev-10`

**题目**：What must the final report contain, and where must the code be published?
**必需段落**：`P025`（报告须含什么）+ `P026`（代码放 GitHub）

| 阶段 | P025 | P026 | dev-10 Recall |
| --- | --- | --- | --- |
| 修复前 | 子查询第 7 | 子查询第 21 | 0.00 |
| 修复后 | 子查询第 **3** | 子查询第 **1** | 0.50 |

**为什么还差一半**：拆题是对的，两个子查询各自都能把必需段落在前 3 拿到；问题在融合。第一个子查询 "what must the final report contain" 的排名是

```
1. P023  (December 25, 23:59 | Final report due …)
2. P031  (What "matched budget" means here …)
3. P025  (At most six pages … motivation, related work …)   ← 正确答案
```

`coverage_fuse` 每个子查询只保留 **top-1 席位**，而 top-1 被 `P023`（标题里也有 "Final report"）占走；`P025` 只能靠融合分争取剩余席位，在 `top_k=5` 下被挤出。

**三个候选解法（都没在本轮采用）**：

1. 提高每组席位数 —— 实测可达 Hit=1.000，但会牺牲 MRR 且设计退化（见 §6），**不建议**；
2. 让子查询的 top-1 更准（同义词继续扩到 "contain" 语义）—— 会明显过拟合到这道题，**不建议**；
3. 引入语义检索（embedding / 交叉编码器重排）—— 真正对症，但会增加延迟与依赖，属于 B 侧接入后连同生成一起进消融表的事。

结论：**这是已知缺口，不是未完成项。** 它正好是"查询规划 + 检索融合"这条线下一步要研究的问题，报告里应作为局限与后续工作写清楚。

---

## 8. 复现

```bash
cd ~/Desktop/CSC5051

# 1. 语料没漂
python -B -m scripts.build_corpus --verify

# 2. 段落能回查原文（367/367）
python -B -m scripts.verify_passages

# 3. 主表（三组配置 × 18 题 × 3 次）
python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3

# 4. 一道题的交接包
python -B -m scripts.export_handoff --question-id dev-03 --config v0

# 5. 小批段落
python -B -m scripts.export_batch

# 6. 候选语料探针（选语料时才需要）
python -B -m scripts.probe_source --preset
```

随机性说明：检索本身**无随机性**（无采样、无随机初始化）。两次独立跑批（`20261126-043810` 与 `20261126-045951` 修复前）逐题 `retrieved` 列表完全一致，耗时差异仅来自机器负载。

---

## 9. 局限

1. **单语料**：所有数字只对 `csc5051-guide-v1` 成立。跨语料泛化未验证（探针报告里另外三个候选的规模与质量已量过，但没建正式库）。
2. **手工词表**：中英术语表 + 英文同义词表都是人工维护，是这套方法的已知上限。
3. **开发题调参**：`EN_SYNONYMS` 与融合参数是在 18 道开发题上定的；正式测试集由 C 定稿后需在新题上复核，防止对开发题过拟合。
4. **延迟口径**：报的是纯检索耗时（0.14–1.31 ms），**不是**端到端延迟。生成模型的耗时会主导最终数字，需 B 接入后重测。
5. **不可答题**：目前只记录检索结果，没有"检索到证据就该答、没有就该拒答"的判定逻辑——那是 B/C 的拒答与评分环节。

---

## 10. 交接

**给 B**：读 `handoff/dev-03-v0.json` 的 `evidence[]`，四项字段即计划书 §3 的 A→B 契约（`passage_id` / `text` / `source_url` / `corpus_version`）。生成时只允许引用 `evidence[]` 里的段；列表中的干扰段（如 `P355`/`P291`）被引用即判错引。

**给 C**：同一份 JSON 末尾有 `gold`（`support_ids`、`points[].expect_contains`），可直接做逐要点判定；批量记录在 `eval/results/*.json` 的 `runs[].records[]`。

**共同要求**：任何交接记录都必须带 `corpus_version` 与 `trace_id`，否则无法回查。

**组内待定**：语料投票见 [docs/A-corpus-candidates.md](A-corpus-candidates.md) §5；`dev-10` 的处理方式（接受为局限 / 下一轮做语义检索）需组内定。
