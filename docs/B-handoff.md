# B 交接 · 生成与集成

- **负责人**　项目组长（B）
- **开发分支**　`feat/b-generation`、`feat/graphrag`
- **语料版本**　`csc5051-guide-v1`

## 2026-12-14 · v1.0.0 正式材料

- [最终报告](../资料/D10-Report-Final.pdf)含三人署名、分工及生成式 AI 使用声明。[技术海报](../资料/D10-Poster-Final-A2.pdf)采用已选定的第二版。两份 Overleaf 源码见 [README](../README.md)。
- 旧稿与组内演练材料已在仓库外保留。原始问答输出、金标、图谱和离线复现代码沿用 `3043f35`。
- 从报告源码目录运行 `python verify_contrasts.py "<仓库根目录>"` 可复核配对检验及预算表。正式项目入口仍是 `python -B -X utf8 -m scripts.verify_release`。

## 2026-12-13 · 合并前审查与离线复现

- 正式消融已完成。保留原始 200 条硅基流动预测、冻结金标、主表及盲审。GraphRAG 四个阶段单独归档，详见 [补充实验](GraphRAG-stage4.md)。同一留出集复测的 160 条回答使用官方 DeepSeek 服务，V2 为 21/40，原主表 V2 为 22/40。
- 新增 `python -B -X utf8 -m scripts.verify_release`，验证主表、图文件、开发题与留出题评分、复核记录和两轮 V2 排名。图实验环境版本见根目录 requirements-graph.txt。日常离线验证无需额外依赖。
- 清理 A 的五轮中间检索结果和配套日志。20261126 的 032948、033043、033101、043810、045951 批次可从 Git 提交 e7ea3ae 找回。最早一轮为 370 段，当前只保留 367 段的 050358 批次和阅读入口。该历史排名与当前统一 RRF 的方法有差别。
- 保留各阶段的 cache.zip 用于离线回放，排除解压缓存、密钥文件、本地权重和临时复算输出。通过 Git 属性保护按字节校验的图文件，避免换行转换造成校验失败。
- 同步 README 与组内阅读说明。当时的英文审阅稿和中文手册对应原始主实验。

## 早期生成阶段记录

B 已完成四项实验修复、V0–V4 的生成管线和批跑入口。已用真实 DeepSeek 调用验证两道开发题。C 冻结题集后，可从统一入口运行正式消融并导入逐题结果。

## 修改与验证记录

| 日期 | 修改 | 验证结果 |
| --- | --- | --- |
| 2026-11-27 | 在 `rag/pipeline.py` 将 V0、V1、V2 的融合策略统一为 RRF。V0→V1 只新增查询规划，V1→V2 新增字符三元组检索器。 | 检查了 V0 和 V1 的实际配置差异，并复跑同一开发题集。 |
| 2026-11-27 | `scripts/build_corpus.py --verify` 从段落正文重算哈希，并与保存值、语料清单和重建结果核对。评测入口要求题集声明匹配的 `corpus_version`。 | 现有 367 段通过。修改正文、改正文后重算保存的哈希、修改清单哈希，以及重复段落 ID 均被检出。题集版本错误或缺失时退出，未生成报告或日志。 |
| 2026-11-27 | `scripts/run_experiments.py` 将未定义指标导出为 JSON `null`。 | 用严格解析器读取新报告。不可回答题的 Recall、Hit、MRR、nDCG 为 `null`，可回答题的分数仍为数值。 |
| 2026-11-27 | README 的检索复现入口改为 `scripts.run_experiments`。 | V0–V2 离线检索可以重跑。 |
| 2026-11-27 | 用 `rag.cli --generate` 接入 DeepSeek 生成基线。 | 使用模拟响应验证了请求、答案 JSON、引用和缺少密钥时的退出行为。随后使用真实 API 跑通 `dev-03`，两项答案与引用均通过核对。 |
| 2026-11-27 | 用相同模型试跑 V1、V2 的生成。 | `dev-03` 两个日期及 `P022`、`P023` 引用都通过核对，输出字段与 V0 一致。 |
| 2026-11-27 | 实现 V3 草稿审阅，保存草稿、审阅问题和修订稿。 | 用故意漏掉报告日期、添加无据彩排的样例真实试跑，补齐报告日期并删掉彩排说法。模拟测试确认纯引用问题交给 V4。 |
| 2026-11-27 | 实现 V4 引用修复，保存修复前后的引用与缺少证据的主张。 | 真实试跑改正海报错引、补上报告漏引并标记无据的彩排说法。模拟测试确认答案正文保持原样。 |
| 2026-11-27 | 新增统一批跑入口，输出逐题 JSONL、各阶段耗时、调用次数及 token 用量。 | 检查了五组输出结构、失败行保存、题集版本校验、拒绝覆盖已有结果和离线检索兼容性。用两道开发题复跑了全流程。 |
| 2026-11-27 | 清理初期离线海报演示及 P3 文件，将计划书的联调示例换为 `dev-03`。 | 正式问答和两种实验入口通过离线验证。 |

### 可选产物清理 · 2026-11-27

| 已删除文件 | 原因 |
| --- | --- |
| `eval/b-check/generation/dev-03-v1-deepseek-flash-20261127-050455-799Z.json` | 五组试跑 JSONL 已包含 V1 的 `dev-03` 结果。 |
| `eval/b-check/generation/dev-03-v2-deepseek-flash-20261127-050457-299Z.json` | 五组试跑 JSONL 已包含 V2 的 `dev-03` 结果。 |
| `handoff/batch-a.jsonl` | 早期的 11 段证据包，可用 `scripts.export_batch` 重新生成。 |
| `handoff/batch-a.md` | 同一批证据的可读版，可随 JSONL 一起重新生成。 |
| `scripts/probe_source.py` | 课程指南语料已选定，历史筛查结果保存在选型说明中。 |

### 修复后的开发集复跑

固定 `top-k=5`，每题重复 3 次。18 道开发题中 17 道可回答。下表记录检索结果，正式报告还需测量生成质量、引用正确性、回归通过率和端到端延迟。

| 配置 | Recall@5 | 找齐全部证据 | MRR@5 |
| --- | ---: | ---: | ---: |
| V0 · BM25 | 0.971 | 16/17 | 0.941 |
| V1 · 加查询规划 | 0.971 | 16/17 | 0.941 |
| V2 · 加检索器集成 | 1.000 | 17/17 | 0.902 |

V2 找齐了 V0、V1 漏掉的 `dev-10`。A 的历史实验文件保留原来的配置与数字，新一轮对比使用这次统一 RRF 后的结果。

### dev-03 真实调用 · 2026-11-27

使用 V0 和 DeepSeek 官方 API 的 `deepseek-flash`，对同一开发题调用一次。海报截止 **12 月 17 日 17:00** 引用 `P022`，最终报告截止 **12 月 25 日 23:59** 引用 `P023`。两项都与标准答案和语料原文一致。此次端到端延迟为 **867.592 ms**。 [逐题 JSON](../eval/b-check/generation/dev-03-v0-deepseek-flash-20261127-042703-737Z.json)

### 两道开发题的五组实跑

第一轮五组都指出材料未给出期末考试分数，但均附带无关的期末项目分数，并返回 `abstained: false`。据此明确了生成与审阅的拒答规则，并用同样的两个问题复跑。 [第一轮原始 JSONL](../eval/b-check/generation/dev-03-dev-15-v0-v4-20261127-051117-214Z.jsonl)

| 配置 | `dev-03` 答案与引用 | `dev-15` 拒答标记与引用 | 每题调用 |
| --- | --- | --- | ---: |
| V0 | 通过 | 失败 | 1 |
| V1 | 通过 | 失败 | 1 |
| V2 | 通过 | 失败 | 1 |
| V3 | 通过 | 通过 | 2 |
| V4 | 通过 | 通过 | 3 |

复跑共写入 10 条记录，DeepSeek 返回总计 16,727 token，端到端耗时约 0.74–3.18 秒。V3 和 V4 都返回 `abstained: true` 和空引用，答复文字仍提及期末项目分数作为背景。本小样本检查只看 `dev-03` 的答案要点与证据，以及 `dev-15` 的拒答标记与引用。正式指标使用 C 冻结的留出题集。 [复跑 JSONL](../eval/b-check/generation/dev-03-dev-15-v0-v4-20261127-051305-096Z.jsonl)

## 给 C 的接口约定

- 试跑使用 [A 的 dev-03 证据包](../handoff/dev-03-v0.json) 中的同一道问题，由对应版本现场检索。生成器收到问题和各段的 ID 与正文，审阅与修复额外收到前一阶段的答案。C 用 `gold` 核对标准证据 `P022`、`P023`。
- 生成输出按 [项目计划书](../D10-Agentic-RAG-项目计划书.md) 提供 `question_id`、`answer`、`citations[{claim, passage_id}]`、`retrieved_ids`、`abstained`、`latency_ms` 和 `status`，另附语料版本和模型名。`invalid_citation_ids` 标记检索集合之外的引用，原引用保留供 C 评分。段落是否支持引用的说法由 C 核对。
- C 的题集须声明实际使用的 `corpus_version`。读取逐题检索 JSON 时，`null` 表示该指标不适用。
- 批跑结果里，`status=ok` 表示管线已运行完成，答案质量由 C 评分。`draft`、`review` 和 `repair` 分别保存草稿、审阅结论和引用修改。`stages` 记录各阶段状态、耗时、模型和可用的 token 用量。`usage` 是逐题合计，缺失的 token 用量为 `null`。
- 如有模型调用失败，批跑会保存含错误阶段的记录并退出。可指定未完成的题号与配置，使用新的输出文件重跑。

## 复跑命令

### 生成基线

官方 Chat Completions API 请求使用模型 ID `deepseek-flash`、JSON 输出、关闭思考模式、`temperature=0` 和最多 1024 个输出 token。DeepSeek 文档当前将该 ID 对应到 DeepSeek-V4.1-Flash-1017。延迟从预热完成后的检索开始计时，包含生成请求和回答解析。 [DeepSeek 模型文档](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/) · [Chat Completions 文档](https://api-docs.deepseek.com/api/create-chat-completion/)

本地可将密钥单独一行存到用户目录下的 `~/.d10-agentic-rag/deepseek-api-key.txt`。如同时设置了 `DEEPSEEK_API_KEY`，命令优先使用环境变量。从仓库根目录执行以下命令。

```shell
python -B -m rag.cli --config v0 --generate --question-id dev-03 --question "When is the poster due, and when is the final report due?"
```

### 五组批跑

```shell
python -B -m scripts.run_answer_experiments --question-id dev-03 --question-id dev-15 --out eval/b-check/generation/dev-smoke.jsonl
```

`--configs v0 v1 v2 v3 v4` 可显式指定要跑的配置和顺序。正式评测用 `--questions` 指定已冻结的题集，省略 `--question-id` 即可按题批跑。记录已有结果的文件应保留，新跑使用新路径。

### 离线检索

在仓库根目录执行。输出目录和日志使用独立路径，方便与 A 的历史报告对照。

```shell
python -B -m scripts.build_corpus --verify
python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3 --out-dir eval/b-check/retrieval --log eval/b-check/retrieval.jsonl
python -B -m scripts.export_handoff --question-id dev-03 --config v0 --out-dir eval/b-check/handoff
```
