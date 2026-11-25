# A 侧交接：语料、检索基线与首个交接包

- 生成时间：2026-11-26（Asia/Shanghai）
- 语料版本：`csc5051-guide-v1`
- 基线配置：V0 Classic RAG（BM25，top_k = 5）
- 交付题：`dev-03`（多段可答）
- 复现：`python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3`

---

## 0. 结论速览

| 项目 | 结果 |
| --- | --- |
| 语料 | `csc5051-guide-v1`：课程指南 `final-project.html`，367 段 / 173,237 字符，快照 sha256 `e94d9637…`，发布修订 "updated Nov. 13th, 2026" |
| 段落可回查性 | **367 / 367** 全部能在冻结快照中定位到原文，章节锚点全部存在 |
| 基线召回 | V0：Recall@5 **0.971** / Hit@5 0.941 / MRR@5 **0.941** / nDCG@5 0.934（18 题，17 题可答） |
| 基线开销 | 每题 1 次检索调用，平均 0.14 ms（p95 0.20 ms） |
| 交付题结果 | `dev-03` 返回 `P023`(1)、`P022`(2)、`P282`、`P291`、`P355`；必需段落 `P022`+`P023` **全部命中** |
| 完整管线 | V2：Recall@5 **1.000** / Hit@5 **1.000**，17 道可答题全部完整召回 |
| 已知缺口 | 无。`dev-10` 已在 V2 上解决（见 §7）；V0/V1 不通过是配置设计使然，非缺陷 |

**需要小组决定的一件事**：仓库里没有 Issue 记录语料决定，而 README 写明"正式应用领域、语料和模型由小组共同确定"。本交接默认以 `csc5051-guide-v1` 为正式语料——若组内认可，在 Issue 里记一句即可冻结；若不认可，见 §2 的候选来源表。

---

## 1. 仓库与语料现状

查证结果（2026-11-26）：

- 远端 `zzzpcAxel/D10-Agentic-RAG`（private，默认分支 `main`）共 8 个文件：`README.md`、计划书、`examples/poster_qa/` 六件。**没有 `corpus/`、`rag/`、`eval/`**。
- **Issue 数为 0**（open 与 closed 均为空），最近一次提交是 2026-11-21 "Add D10 project plan and onboarding example"。
- 本地 `~/Desktop/CSC5051/` 已有一套完整的 A 侧实现（corpus / rag / eval / scripts / handoff），**但该目录不是 git 仓库**，产物尚未提交到远端。

也就是说：语料决定在仓库层面**尚未书面确认**，但本地已有可直接运行候选语料。本交接按"候选 1 已实现"处理，其余三行留给小组讨论。

---

## 2. 候选语料（若领域需重选）

四个候选已用同一套切段参数与同一套检查实测过，完整数据与判读见 **[docs/A-corpus-candidates.md](A-corpus-candidates.md)**，探针可复算：`python -B -m scripts.probe_source --preset`。

| 候选 | 段数 | 可读散文 | 事实密度 | 判断 |
| --- | --- | --- | --- | --- |
| `course-guide`（课程指南，已建 v1） | 367 | 1.000 | 0.294 | **可用，推荐** |
| `rfc-9110`（HTTP 规范） | 868 | 0.997 | 0.246 | 可用，适合当第二源 |
| `python-docs`（单模块页样本） | 44 | 1.000 | 0.227 | 单页太小，需整站另算 |
| `lecture-slides`（Lecture 8，98 页 PDF） | 273 | 0.670 | 0.205 | 段落切不开、1/3 是乱码，不建议 |

**建议**：取 `course-guide` 作为正式语料（零额外成本，天然带 `published_revision` 与快照哈希）；若想覆盖"跨文档可答"，把 `rfc-9110` 作为第二个 source 加进 `corpus/sources.json`——语料层已按 `source_id` 多源设计，加源不需要改检索代码。投票选项见该文档 §5。

---

## 3. 检索基线

**定义**（V0 Classic RAG，一次检索、不拆题）：

- 索引单元 = `section 路径 + 正文`（标题提供正文没重复的领域词）
- 检索器 = BM25；分词为「英文前缀折叠 + 中文 bigram」，另有一份**双语术语表**把中文词映射到英文（`海报 → poster`、`截止 → due/deadline`），中文题靠它才能命中英文段落
- 参数：`top_k = 5`、`per_query_k = 5`、`merge = rrf`
- 每次查询 1 次检索调用

**结果**（`eval/results/20261126-043810.md`，每题重复 3 次取均值）：

| 配置 | Recall@5 | Hit@5 | MRR@5 | nDCG@5 | 平均延迟 (ms) | p95 (ms) | 调用次数 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V0 Classic RAG | 0.971 | 0.941 | **0.941** | 0.934 | 0.14 | 0.20 | 1.00 |
| V1 +Query Planner | 0.971 | 0.941 | 0.814 | 0.848 | 0.29 | 0.59 | 2.28 |
| **V2 +Retriever Ensemble** | **1.000** | **1.000** | 0.809 | **0.859** | 1.31 | 2.12 | 4.56 |

> 三轮修复（索引卫生 / 查询同义词 / 光义动词停用）的动机、改动与效果见 [docs/A-results.md](A-results.md) §5，累计效果见同文档 §4.2。
>
> 基线只统计可答题（17 题）。`calls` 是每题检索调用次数，作为延迟预算的代理指标——真正的端到端延迟要等 B 接上生成模型才算得出来。
>
> 注意：V1/V2 的 Recall 与 V0 持平但 MRR/nDCG 更低，说明现有 planner 与集成在本语料上**没有增益**。这是消融实验的真实起点，不是 bug，报告里应照实写。

---

## 4. 一道正式开发题的实际运行：`dev-03`

**问题**：When is the poster due, and when is the final report due?
**配置**：V0 Classic RAG（top_k=5，BM25，单次检索）
**命令**：`python -B -m scripts.export_handoff --question-id dev-03 --config v0`

| 排名 | 段落 ID | 分数 | 分数来源 |
| --- | --- | --- | --- |
| 1 | `P023` | 32.625 | bm25#1 |
| 2 | `P022` | 30.995 | bm25#2 |
| 3 | `P282` | 23.780 | bm25#3（干扰：Track G 竞赛说明） |
| 4 | `P291` | 14.810 | bm25#4（干扰：竞赛截止日期） |
| 5 | `P355` | 13.197 | bm25#5（干扰：提案模板） |

- 检索调用 **1** 次，检索耗时 **0.21 ms**（已排除索引构建），`trace_id = 6a39d40e1c05`
- 必需段落 `P022`、`P023` **均在前 5**，且 `P023` 排第 1
- 完整机器可读记录：`handoff/dev-03-v0.json`

### 4.1 返回段落的原文、来源与版本

**`P023`**（rank 1）

- 来源：`https://nlp-course-cuhksz.github.io/final-project.html#schedule`
- 章节：Final Project Guide & Challenge Tracks > 2 Schedule, deliverables and grading
- 版本：`csc5051-guide-v1`　段落哈希：`06b80e90c65c0116…`
- 回查：`corpus/raw/final-project.html` 偏移 **9677**

> December 25, 23:59 | Final report due The final project contributes 55 points to the course grade (poster 10, report 45). Bonuses: TA favourites (+2), instructor favourites (+1), early-bird submission (+2), code reproducibility (+1); a serious ethics concern costs 1 point; the project credit is capped at 55. Details are in the course grading policy.

**`P022`**（rank 2）

- 来源：`https://nlp-course-cuhksz.github.io/final-project.html#schedule`
- 章节：Final Project Guide & Challenge Tracks > 2 Schedule, deliverables and grading
- 版本：`csc5051-guide-v1`　段落哈希：`3f096c314845e520…`
- 回查：`corpus/raw/final-project.html` 偏移 **9019**

> Dates follow the course schedule (Shenzhen time, UTC+8). Submission links and presentation logistics are announced in class. Date | Milestone October 30 | Final project released (with Lecture 6) November 6 | Lecture 7: LLM Agents and Harness Engineering (background for Track A) November 13 | Lecture 8: Final Projects and Research Sharing November 20 | Team formation and optional one-page proposal due (one week after Lecture 8) December 17, 17:00 | Poster submission due (the teaching team prints posters submitted on time; late posters are printed by the team) December 18 | Final project poster presentations: a 4-minute pitch per team, rated by other groups and TAs

> 说明：`P282`/`P291`/`P355` 是被检索出来但**不被 gold 支撑**的段落。B 如果引用它们来描述"海报截止/报告截止"，就属于引用错段——这正是 C 的引用正确性指标要抓的情形。

---

## 5. 段落可回查性核验

"ID 能查回原文"在本项目里是一条可复算的断言，不靠人工比对：

1. 段落文本的 sha256 与 `corpus/v1/manifest.json` 记录一致；
2. 段落文本在冻结快照的抽取文本中**连续出现**（表格行的 ` | ` 分隔按"空格"归一后再匹配）；
3. `source_url` 的章节锚点（如 `#schedule`）在快照 HTML 里确实存在 `id=`；
4. 记录段落在该抽取文本中的字符偏移，供人工跳转。

抽取文本 = `rag.ingest.node_text(parse_dom(raw_html))`，是快照的纯函数，所以偏移可随时复算。

**结果：367 / 367 段全部定位成功，锚点缺失 0 段。**

- 复算：`python -B -m scripts.verify_passages`
- 全量记录：`handoff/passage_trace.json`（每段含 offset / match_form / anchor / hash）
- 摘要：`handoff/passage_trace.md`

---

## 6. 小批交接段落（11 段）

`python -B -m scripts.export_batch` → `handoff/batch-a.jsonl` / `handoff/batch-a.md`

| 段落 | 章节 | 用途 |
| --- | --- | --- |
| `P022` | schedule | 海报截止 12-17 17:00、每组 4 分钟（dev-01/02/03/16） |
| `P023` | schedule | 报告截止 12-25 23:59、55 分构成、加分项（dev-03/05/06） |
| `P025` | schedule | 正文最多 6 页、贡献声明与生成式 AI 声明（dev-04/10/17） |
| `P026` | schedule | 代码放 GitHub 及复现材料（dev-10） |
| `P027` | schedule | 组队规模 2–3 人（dev-11） |
| `P208` | trackD | D9 医疗/法律证据链任务描述（备用） |
| `P209` | trackD | D9 的指标与四周计划（dev-09） |
| `P210` | trackD | D10 要求：四模块、四项指标、三项交付（dev-07/08/18） |
| `P345` | toolbox | 推荐框架 DSPy / LangGraph（dev-14） |
| `P354` | playbook | matched budget 的定义（dev-13） |
| `P360` | faq | 能否单人完成（dev-12） |

每行在 `batch-a.jsonl` 里都带 `text`、`source_url`、`corpus_version`、`text_sha256`、`offset_in_snapshot_text`、`used_by_questions`。

---

## 7. 跨段题 `dev-10`：从失败到通过

**题目**：What must the final report contain, and where must the code be published?
**必需段落**：`P025`（报告须含什么）+ `P026`（代码放 GitHub）

| 阶段 | `P025` 子查询排名 | `P026` 子查询排名 | V0 | V1 | V2 |
| --- | --- | --- | --- | --- | --- |
| 初始 | 第 7 | 第 21 | ✗ | ✗ | ✗ |
| 索引卫生 + 查询同义词 | 第 3 | 第 **1** | ✗ | ✗ | ✗ |
| **+ 光义动词停用** | 第 **2** | 第 **1** | ✗ | ✗ | **✓** |

V2 实跑：`['P023', 'P026', 'P364', 'P025', 'P292']`，两个必需段落都在前 5。

**关键修复**：`contain` / `include` / `list` 这类**光义动词**语义负载在名词上，但语料里罕见、IDF 高，会把 "budget" 之类无关段落顶到正确答案前面（`P031` 靠一句 "environments contain" 排到第 2）。把它们按停用词处理后，`P031` 掉到第 26，`P025` 升到第 2。

**为什么 V0/V1 仍不通过**，这是配置设计，不是缺陷：

- V0 只出一张列表，两个要点要挤进 5 个位置——经典 RAG 的对照组就该是这个能力边界；
- V1 每个子查询保留 1 席，第一席被 `P023` 占走；把 `reserve_per_group` 调到 2 能让 V1 也通过，但会破坏"相邻两组只差一个模块"的可归因性；
- V2 的 char-3gram 一路把 `P025` 带进融合结果，所以两个要点都进得来——**检索器集成的作用正是补拆题漏掉的段落**。

完整数据见 [docs/A-results.md](A-results.md) §5.3–§7。

## 8. 给 B 和 C 的接入方式

**B（生成与集成）**

- 读 `handoff/dev-03-v0.json` 的 `evidence[]`，每项含 `passage_id` / `text` / `source_url` / `corpus_version`；这四项就是计划书 §3 约定的 A→B 证据字段，不需要再解析 `passages.jsonl`。
- 生成时只能引用 `evidence[]` 里的 `passage_id`；`P355`/`P291`/`P024` 在列表里但不支撑答案要点，引用它们会被 C 判为引用错段。
- 期望输出字段（计划书 §3）：`question_id`、`answer`、`citations[{claim, passage_id}]`、`retrieved_ids`、`abstained`、`latency_ms`、`status`。

**C（评测与实验）**

- 同一份 `handoff/dev-03-v0.json` 末尾带 `gold`：`answerable`、`support_ids`、`points[{point_id, text, support_ids, expect_contains}]`，可直接做逐要点判定。
- 批量检索结果在 `eval/results/20261126-043810.json` 的 `runs[].records[]`，含逐题 `retrieved` / `recall` / `hit` / `mrr` / `ndcg` / `latency_ms` / `calls`。
- 题集文件：`eval/dev_questions.json`（18 题，可答 17 题；正式题集按计划书由 C 定稿）。

**三人共同约定**：任何交接记录都必须带 `corpus_version` 与 `trace_id`，否则无法回查。

---

## 9. 本次改动的文件

| 文件 | 作用 |
| --- | --- |
| `docs/A-results.md` | 新增：结果说明（基线、修复、消融发现、缺口、局限） |
| `rag/types.py`、`rag/corpus.py` | 修复：索引不再收录与全库共享的文档标题段（`heading_topic`） |
| `rag/text.py` | 修复：查询侧英文同义词扩展（`EN_SYNONYMS`，只增不改）+ 光义动词停用词（`LIGHT_VERBS`） |
| `rag/fusion.py`、`rag/pipeline.py` | 新增：覆盖融合的每组席位参数 `reserve_per_group`（默认 1，扫参结论见 A-results §6） |
| `scripts/probe_source.py` | 新增：候选语料探针（五项检查 + HTML/PDF 两套抽取适配） |
| `docs/A-corpus-candidates.md` | 新增：四源实测对比与投票建议 |
| `corpus/probe/` | 新增：探针快照与 `report.{json,md}` |
| `scripts/verify_passages.py` | 新增：段落→快照的可回查性核验（哈希 / 连续子串 / 锚点 / 偏移） |
| `scripts/export_handoff.py` | 新增：把一道题的一次真实检索打包成 B/C 可直接吃的 JSON + Markdown |
| `scripts/export_batch.py` | 新增：切出小批交接段落（带原文、来源、版本、偏移、使用它的开发题） |
| `handoff/passage_trace.{json,md}` | 367 段的回查记录 |
| `handoff/dev-03-v0.{json,md}` | `dev-03` 的实际运行交接包 |
| `handoff/batch-a.{jsonl,md}` | 11 段小批交接 |
| `eval/results/20261126-050358.{json,md}`、`latest.md` | 最终基线数字（修复前为 `20261126-043810`，累计对照见 A-results §4.2） |

语料文件（`corpus/v1/`、`corpus/sources.json`、`corpus/raw/`）本次**未改动**：修复只发生在检索侧（索引文本与查询扩展），语料哈希与段落 ID 完全不变——这是"修检索不动语料"的边界，改语料必须切新版本。

---

## 10. 待确认

1. **语料投票**：四个候选已实测，选项与成本见 [docs/A-corpus-candidates.md](A-corpus-candidates.md) §5。组内选定后在 Issue 里写明并冻结，之后不再就地修改 `corpus/v1`。
2. 本地仓库已就绪（`feat/a-corpus-baseline`，4 个提交，基于 `origin/main`），**尚未 push**。确认后再推。
3. `dev-10` 的词面差异修复是否放在本轮（改 `rag/text.py` 的术语表 + 剥离 section 全库公共前缀，约 20 行），还是等语料定稿后再动基线。
4. **路径不一致**：计划书 §0 让人跑 `python -B -m prototype.run`，但仓库里的雏形在 `examples/poster_qa/`（README 用的是新路径）。本地 `prototype/` 是旧路径副本，已写进 `.gitignore` 不入库。建议把计划书 §0 的命令改成 `python -B -m examples.poster_qa.run`，否则 B/C 照计划书跑会直接报模块不存在。
