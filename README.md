# D10-Agentic-RAG

**CSC5051 · D10 · Fall 2026**

## When Does Better Retrieval Improve Answers?

[**Interactive demo**](https://qiruihan.github.io/d10-demo/?v=642d6a1) · [A2 poster with QR codes](资料/D10-Poster-Final-A2.pdf) · [Full report](资料/D10-Report-Final.pdf)

Yihang Shen · Pengcheng Zhu · Ruihan Qi

The Chinese University of Hong Kong, Shenzhen

On 40 course-guide questions, query planning and lexical retrieval fusion raised the automatic pass count from **19/40 to 22/40**. In a separate GraphRAG run, adding Local Search increased complete evidence coverage from **8/14 to 11/14** on cross-passage questions. Only one of those three newly covered questions also passed. The supplement reused the same questions and a new baseline, so the results remain exploratory.

| Final materials | Read or print | Editable sources |
| --- | --- | --- |
| English report · 6 pages of text plus references | [Report PDF](资料/D10-Report-Final.pdf) | [Overleaf ZIP](资料/D10-Report-Overleaf-Final.zip) · `d10_report.tex` |
| Technical poster · A2 portrait, 420 × 594 mm | [Poster PDF](资料/D10-Poster-Final-A2.pdf) | [Overleaf ZIP](资料/D10-Poster-Final-Overleaf.zip) · `poster.tex` |

**Offline verification.** From the repository root, use Python 3.12 to run the three commands below. They require only the standard library and use archived predictions. No API key is needed. For the report's paired comparisons and inference budgets, extract the report ZIP outside the repository. In the extracted directory, run `python verify_contrasts.py "<repository path>"` with the path to your clone.

[Main results](eval/c-results/formal-v2-summary.txt) · [GraphRAG results](docs/GraphRAG-stage4.md) · [Question-level audit](eval/graph-stage4/audit.csv) · [中文手册](资料/D10-项目原理与实验手册.pdf) · [快速开始](00-请先阅读.txt)

## 从干净克隆开始

**检索更准，回答就更好吗？** 我们用 367 段课程指南、18 道开发题和 40 道留出题评测问答系统。主实验中，加入查询规划和检索融合后，通过数从 19/40 提高到 22/40。GraphRAG 复测中，G4 在 14 道跨段题里比同轮 V2 多找齐了 3 题的证据，其中只有 1 题新增通过。

使用 Python 3.12（已在 Windows 3.12.7 验证）。在仓库根目录运行以下命令，只用标准库，无需密钥、联网或安装图模型。macOS 和 Linux 可将 `python` 换成 `python3`。

```shell
python -B -X utf8 -m scripts.build_corpus --verify
python -B -X utf8 -m scripts.verify_release
python -B -X utf8 -m unittest discover
```

预期结果为 367 段校验一致、两张表通过数与下方相同、26 项测试通过。`verify_release` 会逐项比较归档评分，检查图索引文件、缓存压缩包、开发集和补充实验复核记录与原回答的对应关系，以及两轮 V2 的检索排名。它读取已保存的模型输出与实测延迟，不发起新推理。要查看草稿、审阅、引用修复之间的变化，运行 `python -B -X utf8 -m evaluation.paired`。

下载或克隆后可在本地浏览器中打开 [知识图谱](eval/graph-stage2/output/explorer.html)、[18 题对照](eval/graph-stage3/compare.html)、[40 题对照](eval/graph-stage4/compare.html)。GitHub 文件预览只显示 HTML 源码。图谱中搜索 `P022` 或社区 `C0027` 可回查原文。

## 主实验 · 五组累加消融

[冻结语料](corpus/v1/manifest.json)来自 CSC5051 课程项目指南的 2026-11-13 修订版。每组使用同一份 [holdout-v2](evaluation/holdout-v2.questions.json) 和 [金标](evaluation/holdout-v2.gold.json)，含 16 道单段题、14 道跨段题和 10 道不可答题。硅基流动 `deepseek-ai/DeepSeek-V4.1-Flash` 共生成 200 条记录，调用 320 次。

| 配置 | 本步变化 | 回归通过 | 支撑度代理 | 引用正确率代理 | 延迟中位数 / P95（秒） |
|---|---|---:|---:|---:|---:|
| V0 | BM25 + 一次生成 | 19/40 | 92.1% | 56.2% | 2.34 / 3.38 |
| V1 | 加查询规划 | 20/40 | 94.3% | 53.1% | 2.42 / 4.83 |
| V2 | 加字符三元组检索与加权 RRF | **22/40** | 94.6% | 56.2% | 2.03 / 4.76 |
| V3 | 加草稿审阅 | 19/40 | 94.6% | 50.9% | 3.80 / 7.85 |
| V4 | 加引用修复 | 19/40 | 97.1% | 52.0% | 5.21 / 9.51 |

## 补充实验 · GraphRAG

使用 DeepSeek 官方 `deepseek-flash` 在相同的 40 题上重新运行四组，共 160 条记录、510 次请求。两轮 V2 的检索结果和顺序逐题相同，但服务商与运行批次不同，回答有差异。**只在下表内与本轮 V2 比较**，不把两轮 V2 合并。

| 配置 | 回归通过 | 支撑度代理 | 引用正确率代理 | 延迟中位数 / P95（秒） | 请求数 |
|---|---:|---:|---:|---:|---:|
| V2 | 21/40 | 94.6% | 54.9% | 0.68 / 1.17 | 40 |
| V2 + 章节标题 | 22/40 | 94.6% | 59.6% | 0.64 / 0.96 | 40 |
| G4 · V2 加 Local Search | 22/40 | 94.9% | 54.7% | 0.78 / 1.16 | 40 |
| Global Search | 17/40 | 100.0% | 29.7% | 1.84 / 2.56 | 390 |

G4 融合 BM25、字符三元组和 Local Search 的原文排名，权重为 1、0.6、0.6，仍取五段。Global 分批阅读 346 个叶社区的报告并汇总。它命中的 32 个金标要点都能找到依据，因此支撑度为 100%，但金标共 54 个要点。标题组多过的 1 题仅涉及日期拼写。

**解读限制**　两轮都采用自动词面评分，改写和未标注的有效引用可能被漏判。各组只跑一轮，调用预算和延迟未对齐。补充实验复用已分析过的留出集，不能作为独立测试集验证。开发题和补充实验的事后 AI 复核单列，主表保留自动分。

### 四个阶段与复现入口

1. [20 段试验](docs/GraphRAG-stage1.md)检查模型接口、抽取质量和用量，保存模型响应和样本。
2. [全量建图](docs/GraphRAG-stage2.md)对 367 段抽取、归并和分社区，得到 3,701 个实体、4,033 条关系和 370 份社区报告。建图与导出由项目脚本实现。
3. [18 道开发题](docs/GraphRAG-stage3.md)比较六组共 108 份答案，使用 GraphRAG 3.3.0 的 LocalSearch、GlobalSearch 和上下文构造器，项目代码适配模型接口与段落引用。
4. [40 道补充复测](docs/GraphRAG-stage4.md)固定配置，检查跨段证据、逐题得失、成本与延迟。

只有重新建图、回放模型应答或运行图查询才需要额外环境。以下 PowerShell 命令在独立环境中安装[主要依赖](requirements-graph.txt)。后续按各阶段文档在同一环境执行。早期 20 段向量试验的版本另见第一阶段说明。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-graph.txt
$env:PYTHONHASHSEED = '0'
$env:LITELLM_LOCAL_MODEL_COST_MAP = 'True'
```

回放图查询还需按第二阶段说明另备 BGE 权重，模型文件未入库。请将缓存解压到新目录，保留仓库中的原始记录。图实验脚本仅在显式加 `--run` 时使用付费 API。下方常规问答的 `--generate` 和 `run_answer_experiments` 会直接调用模型。

## 项目文档与版本说明

- [A 的语料与检索](docs/A-handoff.md) · [B 的生成与集成](docs/B-handoff.md) · [C 的评测与盲审](docs/C-handoff.md)
- [计划书](D10-Agentic-RAG-项目计划书.md)和[选型比较](docs/A-corpus-candidates.md)保留早期决策。最终语料固定为 `csc5051-guide-v1`。
- [中文手册](资料/tutorial.md)介绍 V0–V4 主实验。完整图实验请参阅上面的四份阶段说明。
- `v1.0.0` 固定正式报告、A2 技术海报及两份可编辑源码。报告中的 [3043f35](https://github.com/zzzpcAxel/D10-Agentic-RAG/tree/3043f3544c924edfca0ce5bfa4ff7065db33e5db) 是实验代码和归档数据的版本。main 分支的海报增加了仓库及演示二维码，原版保留在 v1.0.0。本次整理未改动语料、金标、预测或评分逻辑。
- 如需现场回放，下载仓库后在浏览器打开 [40 题对照页](eval/graph-stage4/compare.html)。Q29 展示新增证据的作用，Q23 展示日期写法导致的评分差异。

## 仓库结构

`rag/` 放正式问答代码，`scripts/` 提供运行命令，`corpus/` 固定来源和证据段落，`evaluation/` 保存冻结题集和评分脚本，`eval/` 保存开发题及逐题输出。

```text
D10-Agentic-RAG/
├─ README.md                              # 项目总览、运行入口和复现步骤
├─ D10-Agentic-RAG-项目计划书.md            # 三人分工、接口、实验设计、里程碑
├─ 00-请先阅读.txt                        # 离线验证步骤和资料版本
├─ requirements-graph.txt                 # 可选图环境版本
├─ .gitattributes                         # 固定二进制与图实验归档的原始字节
├─ .gitignore                             # Git 忽略规则
├─ .git/                                  # 本地 Git 提交、分支和索引
├─ rag/                                   # 正式问答代码
│  ├─ __init__.py                         # Python 包标记
│  ├─ cli.py                              # 单题检索或生成的命令行入口
│  ├─ pipeline.py                         # 运行 V0–V2 查询规划、检索和融合
│  ├─ experiment.py                       # 题目与配置指纹、阶段记录校验
│  ├─ answering.py                        # 编排 V0–V4 问答，整理逐题结果
│  ├─ generation.py                       # 调用 DeepSeek 生成、审阅和修复引用
│  ├─ planner.py                          # 把问题拆成子查询
│  ├─ retrievers.py                       # BM25、字符三元组等检索器及接口
│  ├─ index.py                            # 构建词项和字符片段索引
│  ├─ fusion.py                           # 合并多份检索排名，实验使用 RRF
│  ├─ corpus.py                           # 加载已固定版本的语料和清单
│  ├─ ingest.py                           # 解析 HTML、提取正文并切分段落
│  ├─ text.py                             # 文本规范化、分词和词项处理
│  ├─ types.py                            # 段落、证据、子查询和配置的数据结构
│  ├─ graphrag_index.py                   # 早期名词共现图
│  ├─ graph_api.py                        # 模型请求、缓存与内容摘要
│  ├─ graph_compile.py                    # 实体归并、图结构与社区
│  ├─ graph_query.py                      # BGE 编码与 Local、Global 查询适配
│  └─ obs.py                              # 阶段计时和 JSONL 日志工具
├─ scripts/                               # 命令行工具
│  ├─ __init__.py                         # Python 包标记
│  ├─ fetch_corpus.py                     # 抓取并保存来源快照
│  ├─ build_corpus.py                     # 构建版本化语料，或校验段落正文哈希
│  ├─ verify_passages.py                  # 检查段落能否回查到原始快照
│  ├─ migrate_gold.py                     # 语料重新切分后迁移标注的证据段落 ID
│  ├─ export_handoff.py                   # 导出一道题的证据包和评分参考
│  ├─ export_batch.py                     # 导出一批供组员核查的证据段落
│  ├─ run_experiments.py                  # 离线测 V0–V2 检索召回、排名和耗时
│  ├─ verify_release.py                   # 离线复算两轮结果并核验归档
│  ├─ graphrag_pilot.py                   # 早期 G1/G2 试验
│  ├─ graph_sample.py / graph_vectors.py  # 20 段抽取和向量验证
│  ├─ build_graph.py / export_graph.py    # 全量建图、社区报告、向量与浏览页
│  ├─ graph_dev.py / graph_retrieval.py   # 开发集问答与原文排名
│  ├─ graph_heading_control.py            # 开发集标题对照
│  ├─ graph_holdout.py                    # 四组补充实验入口
│  ├─ score_graph_dev.py                  # 图检索开发集客观指标
│  ├─ score_graph_holdout.py              # 补充实验逐题评分和配对比较
│  └─ run_answer_experiments.py           # 批跑 V0–V4，输出答案、引用、耗时和用量
├─ corpus/                                # 语料快照与检索输入
│  ├─ CURRENT                            # 指向当前语料版本 csc5051-guide-v1
│  ├─ sources.json                       # 来源 URL、快照路径和哈希
│  ├─ raw/final-project.html              # 冻结的课程指南网页快照
│  └─ v1/                                 # 当前版本
│     ├─ manifest.json                    # 版本、切分参数、统计和段落哈希
│     └─ passages.jsonl                   # 367 个可检索段落，每行一段
├─ eval/                                  # 开发题和实验结果
│  ├─ dev_questions.json                 # 18 道开发题及标准答案要点和证据
│  ├─ results/                            # A 的离线检索报告
│  │  ├─ 20261126-050358.json                 # A 的历史逐题检索数据和指标
│  │  ├─ 20261126-050358.md                   # 对应的人读版检索报告
│  │  └─ latest.md                        # 指向最后一轮历史检索汇总
│  ├─ b-check/generation/                 # B 的真实模型试跑结果
│  │  ├─ dev-03-v0-deepseek-flash-*.json  # V0 的单题真实试跑记录
│  │  └─ dev-03-dev-15-v0-v4-*.jsonl        # 五组真实试跑，两轮各一份
│  ├─ graph-sample-20.zip                 # 样本、抽取、核查和用量
│  ├─ graph-stage2/                       # 全量图与报告
│  │  ├─ units.json / extraction.json      # 输入和抽取记录
│  │  ├─ graph.json / reports.json         # 合并后的图和报告
│  │  ├─ sha256.json / cache.zip           # 文件校验值和应答归档
│  │  └─ output/                           # Parquet 表、向量、报告、统计与浏览页
│  ├─ graph-stage3/ / graph-stage4/       # 开发集与留出集图实验
│  │  ├─ runs/ / cache.zip                 # 逐题记录和应答归档
│  │  ├─ manifest.json / scores.json       # 冻结参数和自动评分
│  │  ├─ retrieval.json                    # 原文检索排名（仅第三阶段）
│  │  └─ audit.csv / audit.json / compare.html  # 复核与逐题对照
│  └─ c-results/                          # C 的正式产物
│     ├─ formal-v2-siliconflow.jsonl.gz    # 200 条原始问答输出
│     ├─ formal-v2-scores.json.gz          # 自动评分主表数据和逐题记录
│     ├─ formal-v2-summary.txt            # 自动评分及试跑观察
│     ├─ formal-v2-blind-confirmed.json    # 已确认的盲审判断
│     ├─ formal-v2-blind-summary.txt      # 18 条盲审的汇总
│     └─ C-report-final.txt               # 报告的评测、结果与局限小节
├─ evaluation/                            # 正式回归题集和评分入口
│  ├─ __init__.py                         # Python 包标记
│  ├─ holdout-v2.questions.json           # 批跑使用的 40 道题干
│  ├─ holdout-v2.gold.json                # 标准答案要点、证据和可答性
│  ├─ formal.py                           # 校验语料和题集，复算五组正式评分
│  ├─ run.py                              # 逐题评分规则和汇总逻辑
│  ├─ review.py                           # 校验完整批次并生成去掉配置标签的盲审材料
│  └─ paired.py                           # 复算草稿、审阅和引用修复的配对差异及盲审分歧
├─ tests/                                 # 标准库离线回归测试与模拟请求
├─ docs/                                  # 项目成员的说明文档
│  ├─ A-corpus-candidates.md             # 候选语料比较和选型依据
│  ├─ A-handoff.md                       # A 的语料、检索和证据交接说明
│  ├─ B-handoff.md                       # B 的实现记录、验收结果和给 C 的复跑方法
│  ├─ GraphRAG-stage1.md … stage4.md      # 四阶段的方法、结果和复现命令
│  ├─ graph-view.template.html            # 图浏览页模板
│  └─ C-handoff.md                       # C 的数据、评分和模型接入说明
├─ handoff/                               # 可直接用于联调的证据与校验记录
│  ├─ dev-03-v0.json                     # dev-03 的问题、证据和标准答案
│  ├─ dev-03-v0.md                       # 同一证据包的可读版
│  ├─ passage_trace.json                 # 367 段证据的原文定位记录
│  └─ passage_trace.md                   # 原文定位和校验汇总
├─ 资料/                                  # 正式材料和中文手册
│  ├─ D10-项目原理与实验手册.pdf / tutorial.md  # 主实验中文手册及源码
│  ├─ D10-Report-Final.pdf               # 英文报告，正文 6 页
│  ├─ D10-Report-Overleaf-Final.zip      # 报告源码、绘图与配对检验脚本
│  ├─ D10-Poster-Final-A2.pdf            # A2 竖版技术海报
│  └─ D10-Poster-Final-Overleaf.zip      # 海报源码、绘图脚本和图谱子集
└─ logs/                                  # 历史检索日志
   └─ experiment-20261126-050358.jsonl                 # A 的历史检索日志，记录子查询、排名和耗时
```

A 的检索实验从 [`run_experiments.py`](scripts/run_experiments.py) 启动。B 的完整问答实验从 [`run_answer_experiments.py`](scripts/run_answer_experiments.py) 启动，将逐题答案、引用、耗时和用量写成 JSONL。正式评测用 `--questions` 传入冻结的回归题集，离线评分方式见 [C 的交接说明](docs/C-handoff.md)。

## 语料与检索

正式语料是课程指南页面 `final-project.html`。以下维护命令用于抓取、重建和回查原文，可能改写工作区。日常复核使用页面顶部的只读命令。

```shell
python -B -m scripts.fetch_corpus       # 首次抓取，已有快照时跳过
python -B -m scripts.build_corpus       # HTML 清洗并生成 corpus/v1
python -B -m scripts.build_corpus --verify
python -B -m scripts.verify_passages
```

默认检索入口会返回带 `passage_id`、原文、来源 URL 和语料版本的证据，可用 `--json` 交给生成和评测模块：

```shell
python -B -m rag.cli --question "课程报告需要包含哪些内容？" --config v2 --json
python -B -m scripts.export_handoff --question-id dev-03 --config v0
```

## DeepSeek 问答与批量实验（付费）

将密钥存到用户目录下的 `~/.d10-agentic-rag/deepseek-api-key.txt`，或设置 `DEEPSEEK_API_KEY` 环境变量。然后从仓库根目录运行一条课程指南开发题。命令用 BM25 检索证据，再通过 DeepSeek 官方 API 调用一次 `deepseek-flash`。开发时记录的版本为 DeepSeek-V4.1-Flash-1017，服务商别名可能发生变化。 [DeepSeek 模型文档](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)

```shell
python -B -m rag.cli --config v0 --generate --question-id dev-03 --question "When is the poster due, and when is the final report due?"
```

输出为带答案、逐条引用、语料版本和端到端耗时的 JSON。设置、评测字段和验证进度见 [B 的交接说明](docs/B-handoff.md)。

使用同一批量入口运行五种配置。V1 增加查询规划，V2 增加检索器，V3 增加草稿审阅，V4 增加引用修复。每个题目与配置组合输出一行 JSONL，包含各阶段耗时、调用次数和 token 用量。

```shell
python -B -m scripts.run_answer_experiments --question-id dev-03 --question-id dev-15 --out eval/b-check/generation/dev-smoke.jsonl
```

使用 `--questions` 指定 C 冻结的题集文件，`--out` 使用新文件名。批跑会校验题集和语料版本。

## 单独复算主表与在线重跑

正式实验固定语料 `csc5051-guide-v1`（367 段）和题集 `holdout-v2`（40 题）。V0–V4 共保存 200 条输出。模型通过硅基流动调用，API 模型 ID 为 `deepseek-ai/DeepSeek-V4.1-Flash`。五组使用 `temperature=0`、`max_tokens=1024`、`enable_thinking=false` 和 JSON 对象输出。每题调用数依次为 1、1、1、2、3，延迟与调用预算随配置变化。V2 在本次自动词面评分中的通过数最高，为 22/40。 [C 的实验汇总](eval/c-results/formal-v2-summary.txt)

### 离线复算主表

从干净克隆的仓库根目录运行。命令直接读取保存的 gzip 输出，使用冻结金标评分，适用于 PowerShell 和 Bash。输出文件名须尚未使用。

```shell
python -B -m evaluation.formal --gold evaluation/holdout-v2.gold.json --predictions eval/c-results/formal-v2-siliconflow.jsonl.gz --report reproduced-scores.json
python -B -c "import gzip, json; from pathlib import Path; actual = json.loads(Path('reproduced-scores.json').read_bytes()); expected = json.loads(gzip.decompress(Path('eval/c-results/formal-v2-scores.json.gz').read_bytes())); assert actual == expected, 'Scores differ'; print({name: run['summary']['passed_count'] for name, run in actual['runs'].items()})"
```

通过时会打印 `{'v0': 19, 'v1': 20, 'v2': 22, 'v3': 19, 'v4': 19}`，并核对完整逐题评分、延迟及其他指标。离线复算只使用仓库中的数据，无需 API Key。证据支撑度和引用正确性是词面评分代理指标，语义复核见 [18 条盲审小结](eval/c-results/formal-v2-blind-summary.txt)。

### 重新生成答案

在本机配置 `SILICONFLOW_API_KEY` 环境变量或用户目录下的 `~/.d10-agentic-rag/siliconflow-api-key.txt`，再选择硅基流动。下方命令将发起约 320 次模型调用，结果写到新的 JSONL 文件。

```powershell
$env:D10_API_PROVIDER = 'siliconflow'
python -B -m scripts.run_answer_experiments --questions evaluation/holdout-v2.questions.json --out formal-v2-new-run.jsonl
```

在 Bash 中，使用 `export D10_API_PROVIDER=siliconflow` 设置服务商。

## 中间阶段分析与评分误判

从仓库根目录运行以下命令，使用 Python 标准库和归档数据。测试中的模型服务由本地模拟响应替代。

```shell
python -B -X utf8 -m evaluation.paired
python -B -m unittest discover -v
```

五个版本分别生成初稿。V2 和 V3 的最终通过数相差 3 题，其中 V3 初稿已比 V2 少通过 2 题。下表在同一条记录内固定题目和检索结果，只替换对应阶段的答案或引用。引用列使用正确条数 / 总条数。

| 阶段 | 通过数变化 | 新增通过 | 由通过转为失败 | 引用变化 |
|---|---|---|---|---|
| V3 草稿 → 审阅 | 20 → 19 | 0 | holdout-13 | 27/50 → 27/53 |
| V4 草稿 → 审阅 | 20 → 19 | 0 | holdout-13 | 26/50 → 26/50 |
| V4 审阅 → 引用修复 | 19 → 19 | 0 | 无 | 26/50 → 26/50 |

V3 和 V4 各发生 7 次审阅修改。holdout-13 的草稿已说明 README 的两项内容，审阅又把仓库的环境和模型版本要求加进了 README。V4 引用修复改变 5 份引用列表，40 题的通过状态均保持一致。此分析复用归档的阶段输出，只能描述本轮配对变化。

盲审隐藏了配置标签，三种题型各抽 6 条。18 条中自动通过 9 条、复核通过 13 条、判断一致 14 条。4 条分歧均为自动漏判。配对脚本使用原有顺序和随机种子 5051 恢复盲审编号，逐条输出双方理由。

| 题号 | 配置 | 漏判原因 |
|---|---|---|
| holdout-07 | V3 | 三项分数正确，标点及连接词差异导致完整短语未命中 |
| holdout-18 | V1 | P351 与额外的 P067 均支持答案，金标只列 P351 |
| holdout-22 | V3 | P353 支持补充内容，但该引用未匹配到金标要点 |
| holdout-30 | V2 | P356 支持资源预算，金标使用 P362 |

评分器按词面和标注证据 ID 检查。不可答题只检查拒答标志及空引用，正文是否包含臆造细节仍需语义复核。小样本用于定位评分局限，主表保留原始自动分。

## 批跑校验、重试与续跑

新批次每行保存题集版本、题干 SHA-256 和配置 SHA-256。配置包括检索预设、规划参数、阶段提示词、服务商、模型和请求参数。正式评分还检查阶段顺序、模型与调用数、段落 ID、耗时及最终答案与中间记录的一致性。旧版正式归档使用整批内容和金标的固定摘要验证。请保留原有行序。

网络超时、连接中断或 HTTP 408、429、500、502、503、504 时，单个模型阶段最多尝试 3 次，间隔 1 秒和 2 秒。成功阶段的 `request_attempts` 记录请求尝试数，`model_calls` 统计逻辑模型阶段数。等待时间计入延迟。认证错误直接停止。

从新版批跑中断处继续时，沿用原服务商、题集、配置和题目选择，指定一个新输出文件。沿用上文正式重跑示例的环境变量，以下命令会对未完成的组合发起真实请求。

```shell
python -B -m scripts.run_answer_experiments --questions evaluation/holdout-v2.questions.json --resume-from formal-v2-new-run.jsonl --out formal-v2-resumed.jsonl
```

程序先校验已写入的记录，再按原顺序复制成功项。末尾失败或截断的题目与配置组合从生成草稿开始重跑。旧文件保留，已有输出路径会被拒绝。CLI 规划器支持 `rule` 和 `none`，可选的 LLMPlanner 需要通过 Python 注入回调。检索深度和重复次数须为正整数。

## 检索消融复现

`scripts.run_experiments` 用开发题比较 V0、V1、V2，三组统一使用 RRF。题集的 `corpus_version` 须与加载的语料一致。命令生成逐题 JSON、Markdown 汇总和检索日志。

```shell
python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3 --out-dir eval/b-check/retrieval --log eval/b-check/retrieval.jsonl
```

## 附录 · 早期 FastGraphRAG 共现图试验

这是早期 G1/G2 检索对照。上方四阶段实验另用实体与关系建图。以下 PowerShell 命令在仓库根目录执行，使用 Python 3.12。首次安装依赖和 NLTK 资源需要联网，之后可离线运行，无需 API Key。

```powershell
$venv = Join-Path $env:TEMP 'd10-graph-env'
python -m venv $venv
$py = Join-Path $venv 'Scripts/python.exe'
& $py -m pip install "graphrag==3.3.0"
& $py -m nltk.downloader brown treebank averaged_perceptron_tagger_eng punkt punkt_tab
$env:LITELLM_LOCAL_MODEL_COST_MAP = 'True'
& $py -B -X utf8 -m scripts.graphrag_pilot
```

需要逐题排名时，在最后一条命令后追加 `--out "$env:TEMP\d10-graph-dev.json"`。为避免覆盖记录，每次请使用新文件名。

[图索引](rag/graphrag_index.py)使用微软 [FastGraphRAG](https://microsoft.github.io/graphrag/index/methods/) 的 `build_noun_graph` 抽取英文名词短语及其共现关系。每个语料段落保留原有的 `Pxxx` 编号。本次得到 2,853 个节点、27,025 条边，覆盖 367 段中的 366 段。各配置都保留原始段落的 BM25 检索。

查询和排序由本项目实现。BM25 先选出最多 5 个相关短语，每个短语保留一半分数，另一半按共现权重分给相邻短语。孤立短语保留全部分数。再将每个短语的分数均分给来源段落，按段落总分排序。此试验未使用官方 Local Search、Global Search 或生成模型。

[试验脚本](scripts/graphrag_pilot.py)固定使用 `dev-v1` 的 18 道开发题。三组共用 V2 的查询规划与加权 RRF 融合，每题重复检索 3 次。下表只统计 17 道可答题。Hit@5 要求前五条包含该题全部标注证据。

| 配置 | 检索器及权重 | Recall@5 | Hit@5 | MRR@5 | nDCG@5 |
| --- | --- | ---: | ---: | ---: | ---: |
| V2 | BM25 1.0 + char3 0.6 | 1.000 | 17/17 | 0.902 | 0.928 |
| G1 | BM25 1.0 + 图检索 0.6 | 0.971 | 16/17 | 0.814 | 0.837 |
| G2 | BM25 1.0 + char3 0.6 + 图检索 0.6 | 1.000 | 17/17 | 0.882 | 0.904 |

G1 在 dev-10 漏掉部分证据。相比 V2，G2 在 dev-07 和 dev-10 把首条正确证据提前，在 dev-05、dev-12 和 dev-14 将其从第一位降到第二位。这个小样本上 V2 的证据覆盖已经满分，增加图检索后平均排名略降。结果仅反映检索表现，不能推断最终回答或引用质量。
