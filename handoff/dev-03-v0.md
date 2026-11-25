# 交接包 · dev-03 · V0

- 问题：**When is the poster due, and when is the final report due?**
- 语料版本：`csc5051-guide-v1`
- 配置：V0 Classic RAG（top_k=5，retrievers=['bm25']，merge=rrf）
- 检索调用：1 次；检索耗时：0.224 ms；trace_id：`bc739084d242`
- 复现：`python -B -m rag.cli --question "When is the poster due, and when is the final report due?" --config v0 --json`

## 返回的段落（按排名）

### 1. `P023`  score=32.597465

- 来源：https://nlp-course-cuhksz.github.io/final-project.html#schedule
- 章节：Final Project Guide & Challenge Tracks > 2 Schedule, deliverables and grading
- 版本：`csc5051-guide-v1`　段落哈希：`06b80e90c65c0116…`
- 快照回查：`corpus/raw/final-project.html` 偏移 9677（快照 sha256 `e94d963732c54a11…`）
- 各检索器排名：{'q0:bm25': 1}

> December 25, 23:59 | Final report due The final project contributes 55 points to the course grade (poster 10, report 45). Bonuses: TA favourites (+2), instructor favourites (+1), early-bird submission (+2), code reproducibility (+1); a serious ethics concern costs 1 point; the project credit is capped at 55. Details are in the course grading policy.

### 2. `P022`  score=30.963467

- 来源：https://nlp-course-cuhksz.github.io/final-project.html#schedule
- 章节：Final Project Guide & Challenge Tracks > 2 Schedule, deliverables and grading
- 版本：`csc5051-guide-v1`　段落哈希：`3f096c314845e520…`
- 快照回查：`corpus/raw/final-project.html` 偏移 9019（快照 sha256 `e94d963732c54a11…`）
- 各检索器排名：{'q0:bm25': 2}

> Dates follow the course schedule (Shenzhen time, UTC+8). Submission links and presentation logistics are announced in class. Date | Milestone October 30 | Final project released (with Lecture 6) November 6 | Lecture 7: LLM Agents and Harness Engineering (background for Track A) November 13 | Lecture 8: Final Projects and Research Sharing November 20 | Team formation and optional one-page proposal due (one week after Lecture 8) December 17, 17:00 | Poster submission due (the teaching team prints posters submitted on time; late posters are printed by the team) December 18 | Final project poster presentations: a 4-minute pitch per team, rated by other groups and TAs

### 3. `P282`  score=23.747257

- 来源：https://nlp-course-cuhksz.github.io/final-project.html#trackG
- 章节：Final Project Guide & Challenge Tracks > G Competitions: a formal final-project option
- 版本：`csc5051-guide-v1`　段落哈希：`f1b6097c1134afc3…`
- 快照回查：`corpus/raw/final-project.html` 偏移 145193（快照 sha256 `e94d963732c54a11…`）
- 各检索器排名：{'q0:bm25': 3}

> A competition project uses a contest task, dataset or simulator to answer a course research question. You may enter an open competition or run an archived task locally; both count as final projects and use the course poster and report requirements. The leaderboard is a bonus result, not the grade: what we assess is the controlled comparison you ran on a local held-out split. A contest whose final deadline falls after Dec. 25 is fine, as long as the course deliverables are on time. Register a course plan. Identify the contest, track, task, official metric, and the change you will test. Note the model, data, runtime and submission rules (offline notebooks, allowed models, API bans).

### 4. `P291`  score=14.788986

- 来源：https://nlp-course-cuhksz.github.io/final-project.html#trackG
- 章节：Final Project Guide & Challenge Tracks > G Competitions: a formal final-project option > Kaggle, NeurIPS 2026 and other international competitions
- 版本：`csc5051-guide-v1`　段落哈希：`ec73f0fb00fcc31a…`
- 快照回查：`corpus/raw/final-project.html` 偏移 150084（快照 sha256 `e94d963732c54a11…`）
- 各检索器排名：{'q0:bm25': 4}

> BuildArena S02: Human–AI Engineering Challenge tracks and rules | closing soon Nov. 14, 2026 AOE (see Kaggle countdown) | Agent-only design vs. natural-language copilot guidance in a physics simulator. Only for teams with a working prototype; deliver a controller, telemetry and an interaction transcript (brief A3). | A ARC Prize 2026 Paper Track Kaggle · arcprize.org | closing soon papers due Nov. 8 (arcprize.org) / Nov. 9 (Kaggle), 2026 | A write-up documenting a real ARC-AGI-2 or ARC-AGI-3 submission; the prediction tracks closed Nov. 2. The public tasks remain available for program-search and memory studies (brief A8). | A

### 5. `P355`  score=13.189868

- 来源：https://nlp-course-cuhksz.github.io/final-project.html#playbook
- 章节：Final Project Guide & Challenge Tracks > 5 Research playbook > Proposal template
- 版本：`csc5051-guide-v1`　段落哈希：`bcef95034e1448ad…`
- 快照回查：`corpus/raw/final-project.html` 偏移 177063（快照 sha256 `e94d963732c54a11…`）
- 各检索器排名：{'q0:bm25': 5}

> Optional, one page, due with team formation on Nov. 20. Submit through the channel announced by the teaching team.

## 评分参考（C 使用）

- 可答：True　题型：multi_passage　语言：en
- 必需段落：P022, P023

| 要点 | 期望内容 | 支撑段落 | 期望包含的词 |
| --- | --- | --- | --- |
| poster_due | 海报提交截止 12 月 17 日 17:00 | P022 | December 17, 17:00 |
| report_due | 最终报告截止 12 月 25 日 23:59 | P023 | December 25, 23:59 |
