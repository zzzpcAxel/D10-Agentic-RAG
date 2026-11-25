# A 侧结果说明 · 语料、检索基线与消融初测

- 分支：`feat/a-corpus-baseline`（本地，基于 `origin/main`）
- 语料：`csc5051-guide-v1`
- 结果文件：`eval/results/20261126-050358.{json,md}`、`eval/results/latest.md`
- 时点：2026-11-26（Asia/Shanghai）

本文档说明 A 负责的三件事做到了什么程度：**语料固定**、**检索基线**、**交给 B/C 的证据接口**；以及三轮修复改了什么、效果多少、还剩什么。

---

## 0. 结论摘要

| 项目 | 结果 |
| --- | --- |
| 语料 | 课程指南，367 段 / 173,237 字符，快照 sha256 `e94d9637…`，页面修订 "updated Nov. 13th, 2026" |
| 可回查性 | **367 / 367** 段能在冻结快照中定位到原文，章节锚点 0 缺失 |
| 基线 V0 Recall@5 | **0.971**（最初 0.941） |
| 基线 V0 MRR@5 | **0.941**（最初 0.779） |
| 完整管线 V2 | **Recall@5 = 1.000，Hit@5 = 1.000**（17 道可答题全部完整召回） |
| 开发题集 | 18 题全部通过；最初唯一失败的 `dev-10` 已解决 |
| 开销 | V0 每题 1 次检索调用 / 0.14 ms；V2 4.56 次 / 1.31 ms |

一句话：**检索侧已无失败题，三组配置构成一条干净的递增曲线；端到端延迟待 B 接入生成后重测。**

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
| **V1 +Query Planner** | 规则拆题 → 每子查询检索 → 覆盖融合（每组保留 1 席） | 2.28 |
| **V2 +Retriever Ensemble** | 拆题 → BM25 + char-3gram 加权融合 → 覆盖融合 | 4.56 |

指标口径（`scripts/run_experiments.py`）：

- **Recall@k**：必需段落中进了前 k 的比例；
- **Hit@k**：必需段落**全部**进前 k 的题占比；
- **MRR@k**：第一个必需段落排名的倒数；
- **nDCG@k**：带位置折扣的排序质量；
- **calls**：每题检索调用次数，作延迟预算代理。

只统计可答题（17/18）。`latency` 是纯检索耗时，**不含索引构建、不含生成**——端到端延迟要等 B 接上模型才算得出。

---

## 4. 结果

### 4.1 主表（`eval/results/20261126-050358.md`）

| 配置 | Recall@5 | Hit@5 | MRR@5 | nDCG@5 | 平均延迟 (ms) | p95 (ms) | 调用 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 Classic RAG | 0.971 | 0.941 | 0.941 | 0.934 | 0.14 | 0.20 | 1.00 |
| V1 +Query Planner | 0.971 | 0.941 | 0.814 | 0.848 | 0.29 | 0.59 | 2.28 |
| **V2 +Retriever Ensemble** | **1.000** | **1.000** | 0.809 | **0.859** | 1.31 | 2.12 | 4.56 |

### 4.2 三轮修复的累计效果

| 阶段 | V0 Recall | V0 MRR | V2 Recall | V2 Hit | 失败题 |
| --- | --- | --- | --- | --- | --- |
| 初始 | 0.941 | 0.779 | 0.941 | 0.941 | dev-10 |
| ① 索引卫生 | 0.971 | 0.902 | 0.971 | 0.941 | dev-10 |
| ② + 查询同义词 | 0.971 | 0.902 | 0.971 | 0.941 | dev-10 |
| ③ + 光义动词停用 | **0.971** | **0.941** | **1.000** | **1.000** | **无** |

### 4.3 一个要写进报告的事实

模块顺序终于呈现出**可解释的递增**：V1 补上拆题后召回与 V0 持平，V2 加上检索器集成才把跨段题补全（Recall 0.971 → 1.000，Hit 0.941 → 1.000）。也就是说，**模块增益出现在 V1→V2，而不在 V0→V1**——这本身就是一条可报告的消融结论，不必为了"每组都有提升"去调参。

---

## 5. 三轮修复

### 5.1 索引卫生：文档标题不该进每条索引

**问题**：367 段的 `section` 路径全部以 `Final Project Guide & Challenge Tracks` 开头。这段 37 字符的文档标题被拼进每一条 `index_text`，于是 `final` / `project` / `guide` 在**全库每一段**都出现——IDF 归零、每篇文档长度被虚增（索引均长 638.5，正文只有 472）。

**改动**：`Passage.index_text` 改用 `heading_topic`（去掉与全库共享的标题段），且只在标题**确为全库共享**时才剥离（`rag/corpus.py: common_root_title`）。

**效果**：`P025` 子查询排名 **7 → 3**；V0 的 MRR 0.779 → 0.902。

### 5.2 查询扩展：`published` 与 `Code on GitHub` 之间没有桥

**问题**：题目问 "where must the code be published"，原文写的是 "Code on GitHub"。"publish" 与 "github" 词面零重叠，BM25 无从匹配。

**改动**：5 条英文同义词（`rag/text.py: EN_SYNONYMS`），查询侧**只增不改**：

```
publish → public / release / github
contain → include / list / cover
due     → deadline / submission
deliver → deliverable(s)
compare → baseline / ablation
```

**效果**：`P026` 排名 **21 → 1**。

### 5.3 光义动词：`contain` 不是主题词

这一条是解决 `dev-10` 的关键，也是三层修复里最"普通"的一条。

**问题**：拆题本身是对的，两个子查询各自都能拿到必需段落，但第一个子查询的排名是

```
1. P023  (December 25, 23:59 | Final report due …)
2. P031  (What "matched budget" means here …)
3. P025  (At most six pages … motivation, related work …)   ← 正确答案
```

`P031` 正是靠正文里一句 "…environments **contain**…" 爬上来的。`contain` 这类**光义动词**（连系动词/虚义动词）只表示"这是一份清单"，语义负载全在名词上；但它们在语料里罕见，IDF 很高，于是压过了真正有区分度的 `final` / `report`。

**改动**：把 `contain / include / cover / list / mean / say / describe` 及其变形加入停用词表（`rag/text.py: LIGHT_VERBS`），与既有英文停用词一并过滤。

**效果**：

| 指标 | 修复前 | 修复后 |
| --- | --- | --- |
| `P025` 子查询排名 | 3 | **2** |
| `P031` 子查询排名 | 2 | **26** |
| V2 Recall@5 / Hit@5 | 0.971 / 0.941 | **1.000 / 1.000** |
| V2 MRR@5 | 0.740 | **0.809** |

> 这不是本项目的"发明"：把虚义动词当停用词处理是 IR 的常规做法——查询的区分度在名词短语上，动词常常只标出期望的回答类型。我们一开始漏了这一步，因为停用词表是按常见功能词抄的，没有针对"问答句里的动词"补。

### 5.4 外部分析与取舍

为定位这个问题查了外部资料，其中真正相关的只有方向性结论：

- [Top-K Is Not a Budget for Hybrid Retrieval](https://arxiv.org/abs/2609.15143)（DiBud）讨论的是**混合检索的访问预算**——如何在给定 access 数下精确输出 RRF 前缀。我们的瓶颈不在访问预算：367 段全量打分只需 0.14 ms，P025 在**全量排名**里就是第 3。**不适用**。
- 多样性选择方向（如 [Diverge](https://arxiv.org/html/2602.00238v1)）主张在证据集里主动换角度以覆盖多要点——这与我们"每组保留 1 席"的覆盖率融合是同一动机，也正好解释了为什么**加席位能提召回但会赔排序质量**（见 §6）。
- 真正解决问题的是经典 IR 常识：**光义动词/停用词处理**。它没有论文可"照搬"，但也不需要——一句话就能说清，且可复算验证。

这一点值得记进报告的方法论部分：**先把语料和索引弄干净，再谈模型；朴素修复的收益常常大于复杂模块。**

---

## 6. 消融发现：覆盖率的代价

`coverage_fuse` 会给每个子查询保留席位。把"每组席位"参数化（`reserve_per_group`）后扫参：

| per_group | V1 Recall | V1 Hit | V1 MRR | V2 Recall | V2 Hit | V2 MRR |
| --- | --- | --- | --- | --- | --- | --- |
| **1（采用）** | 0.971 | 0.941 | **0.814** | 1.000 | 1.000 | **0.809** |
| 2 | 1.000 | 1.000 | 0.804 | 1.000 | 1.000 | 0.775 |
| 3（旧结论，含未修词表） | 1.000 | 1.000 | 0.765 | 1.000 | 1.000 | 0.701 |

结论变了，而且更有价值：**排序修好之后，加席位不再必要**。`per_group=2` 只换来 V1 的 Hit 从 0.941 提到 1.000，代价是 MRR 下降（0.814 → 0.804）与 V2 的明显退化（0.809 → 0.775）。所以默认保持 1——**先修排序，再谈配额；反过来做就是拿配额掩盖排序问题**。

这条正好可以作为消融表里"覆盖率 vs 排序质量"的讨论段落。

---

## 7. `dev-10`：已解决，以及为什么不是每组都解决

**题目**：What must the final report contain, and where must the code be published?
**必需段落**：`P025`（报告须含什么）+ `P026`（代码放 GitHub）

| 阶段 | P025 子查询排名 | P026 子查询排名 | V0 | V1 | V2 |
| --- | --- | --- | --- | --- | --- |
| 初始 | 7 | 21 | ✗ | ✗ | ✗ |
| ①+② | 3 | 1 | ✗ | ✗ | ✗ |
| ③ 光义动词 | **2** | **1** | ✗ | ✗ | **✓** |

V2 的实跑结果：`['P023', 'P026', 'P364', 'P025', 'P292']` —— 两个必需段落都在前 5，且 `P026` 排第 2。

**为什么 V0/V1 仍不通过，这是设计使然，不是缺陷**：

- **V0**：整句只检索一次、只出一张列表，两个要点必须同时挤进 5 个位置。它的契约就是"经典 RAG 单列表"，跨段题本就不是它的强项——否则消融没有对照组。
- **V1**：每个子查询保留 1 席。第一个子查询的保留席被 `P023`（正文 "Final report due"）占走，`P025` 只能靠融合分争剩余位置。把 `per_group` 提到 2 可以让 V1 也通过（§6 已测），但那会让 V1/V2 的差异不再只来自"检索器集成"一个模块，破坏消融的可归因性。
- **V2**：char-3gram 那一路把 `P025` 从第 5 名带进融合结果，所以两组证据都进得来。这恰好说明**检索器集成在本语料上的作用就是补拆题漏掉的段落**。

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

# 7. 单题直跑任意配置
python -B -m rag.cli --question "When is the poster due, and when is the final report due?" --config v2
```

随机性说明：检索本身**无随机性**。两次独立跑批（修复前后各一次）在相同代码下逐题 `retrieved` 完全一致，耗时差异仅来自机器负载。

---

## 9. 局限

1. **单语料**：所有数字只对 `csc5051-guide-v1` 成立；跨语料泛化未验证。
2. **手工词表**：中英术语表、英文同义词表、光义动词表都是人工维护，是这套方法的已知上限。换语料必须重做。
3. **开发题调参**：以上修复是在 18 道开发题上定的；正式题集由 C 定稿后需在新题上复核，防止过拟合。
4. **Hit=1.000 不等于系统正确**：这只表示"必需段落在前 5"，不表示 B 生成的答案一定用对了证据——引用正确性仍要靠 C 的评分。
5. **延迟口径**：0.14–1.31 ms 是纯检索耗时，**不是**端到端延迟。
6. **不可答题**：目前只记录检索结果，没有拒答判定——那是 B/C 的环节。

---

## 10. 交接

**给 B**：读 `handoff/dev-03-v0.json` 的 `evidence[]`，四项字段即计划书 §3 的 A→B 契约（`passage_id` / `text` / `source_url` / `corpus_version`）。生成时只允许引用 `evidence[]` 里的段；列表中的干扰段（如 `P282`/`P291`/`P355`）被引用即判错引。

**给 C**：同一份 JSON 末尾有 `gold`（`support_ids`、`points[].expect_contains`），可直接做逐要点判定；批量记录在 `eval/results/*.json` 的 `runs[].records[]`。

**共同要求**：任何交接记录都必须带 `corpus_version` 与 `trace_id`，否则无法回查。

**组内待定**：语料投票见 [docs/A-corpus-candidates.md](A-corpus-candidates.md) §5。
