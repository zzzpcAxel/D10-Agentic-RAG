# D10-Agentic-RAG

**CSC5051 · D10 · Fall 2026**

## When Does Better Retrieval Improve Answers?

[**Interactive demo**](https://qiruihan.github.io/d10-demo/?v=642d6a1) · [A2 poster with QR codes](资料/D10-Poster-Final-A2.pdf) · [Full report](资料/D10-Report-Final.pdf)

Yihang Shen · Pengcheng Zhu · Ruihan Qi

The Chinese University of Hong Kong, Shenzhen

We evaluated all nine runs through the official DeepSeek API (deepseek-flash). Lexical fusion and the full review-and-repair pipeline each passed 21 of 40 questions, with median latencies of 0.62 and 1.60 seconds. Adding Local Search in a separate batch improved complete cross-passage evidence coverage from 8/14 to 11/14. Both the hybrid and the matched V2 control passed 22/40.

| Final materials | Read or print | Editable sources |
| --- | --- | --- |
| English report · 6 pages of text plus references | [Report PDF](资料/D10-Report-Final.pdf) | [Overleaf ZIP](资料/D10-Report-Overleaf-Final.zip) · `d10_report.tex` |
| Technical poster · A2 portrait, 420 × 594 mm | [Poster PDF](资料/D10-Poster-Final-A2.pdf) | [Overleaf ZIP](资料/D10-Poster-Final-Overleaf.zip) · `poster.tex` |

**Offline verification.** From the repository root, use Python 3.12 to run the three commands below. They require only the standard library and use archived predictions. No API key is needed. For the report's paired comparisons and inference budgets, extract the report ZIP outside the repository. In the extracted directory, run `python verify_contrasts.py "<repository path>"` with the path to your clone.

[Results CSV](eval/c-results/summary.csv) · [Interactive replay (download HTML)](eval/graph-stage4/compare.html) · [Paired analysis](eval/c-results/comparisons.json) · [项目手册](资料/tutorial.md) · [中文讲解稿](资料/D10-Defense.md)

## 从干净克隆开始

主实验和补充实验均使用 DeepSeek 官方 deepseek-flash，温度 0、关闭思考、单次最多 1,024 个输出词元。固定 367 段课程指南与同一批 40 道题。共 360 份回答、830 次调用、5,161,985 个词元，不含前期建图。网页演示由队友单独维护，本轮数据以本仓库归档为准。

使用 Python 3.12（已在 Windows 3.12.7 验证）。在仓库根目录运行以下命令，只用标准库，无需密钥、联网或安装图模型。macOS 和 Linux 可将 `python` 换成 `python3`。

```shell
python -B -X utf8 -m scripts.build_corpus --verify
python -B -X utf8 -m scripts.verify_release
python -B -X utf8 -m unittest discover
```

核对 367 段原文、两张评分表、图谱索引、开发集复核记录和两轮 V2 排名。26 项测试均可离线执行。用 `python -B -m evaluation.paired` 查看审阅和引用修复前后的变化。

下载或克隆后可在本地浏览器中打开 [知识图谱](eval/graph-stage2/output/explorer.html)、[18 题对照](eval/graph-stage3/compare.html)、[40 题对照](eval/graph-stage4/compare.html)。GitHub 文件预览只显示 HTML 源码。图谱中搜索 `P022` 或社区 `C0027` 可回查原文。

## 主实验 · 五组累加消融

V0 用 BM25 检索。V1 增加拆题，V2 增加字符检索，V3 增加草稿审阅，V4 增加引用修复。固定 16 道单段题、14 道跨段题和 10 道不可答题。

| 配置 | 自动通过 | 支撑度 | 引用正确率 | 中位 / P95 秒 | 调用 | 词元 |
|---|---:|---:|---:|---:|---:|---:|
| V0 | 19/40 | 91.4% | 52.2% | 0.57 / 0.79 | 40 | 36,989 |
| V1 | 20/40 | 91.4% | 56.8% | 0.62 / 0.82 | 40 | 36,854 |
| V2 | 21/40 | 94.3% | 56.5% | 0.62 / 0.82 | 40 | 36,625 |
| V3 | 20/40 | 97.0% | 50.0% | 1.12 / 2.01 | 80 | 77,452 |
| V4 | 21/40 | 97.0% | 49.1% | 1.60 / 2.77 | 120 | 117,410 |

V2 相对 V0 新增通过第 2、23、27 题，第 12 题退步，双侧精确 McNemar 检验 p = 0.625。V3 和 V4 各自的审阅均使第 13 题失分。V4 修复更改 7 份引用列表，删去第 20 题金标未列入的有效来源 P026 后新增通过一题，正文未变。

## 补充实验 · GraphRAG

| 配置 | 自动通过 | 支撑度 | 引用正确率 | 中位 / P95 秒 | 调用 | 词元 |
|---|---:|---:|---:|---:|---:|---:|
| V2 复测 | 22/40 | 94.1% | 56.8% | 0.68 / 0.91 | 40 | 36,571 |
| V2 + 标题 | 22/40 | 94.4% | 60.0% | 0.68 / 1.01 | 40 | 42,326 |
| G4 | 22/40 | 97.2% | 53.8% | 0.77 / 1.24 | 40 | 37,140 |
| Global | 16/40 | 100.0% | 28.6% | 1.85 / 3.09 | 390 | 4,740,618 |

再次调用相同模型。两次 V2 逐题排名全部相同，33 题正文相同，37 题通过状态相同。与同期 V2 相比，G4 在可答题中找齐证据的题数从 20/30 提升到 24/30，跨段题从 8/14 提升到 11/14。第 29 题新增通过，第 16 题因额外引用退步，净变化为零（p = 1）。Global 只命中 54 个要点中的 30 个，30 个均有可见的来源编号。

两表均为词面自动评测，未重新盲审。支撑度只统计已命中的要点，引用正确率按发出的引用计算。每组只跑一次，时间预算未完全对齐。复用留出集的结果需在新题上验证。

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

- [A 的语料与检索](docs/A-handoff.md) · [B 的生成与集成](docs/B-handoff.md) · [C 的评测说明](docs/C-handoff.md)
- [计划书](D10-Agentic-RAG-项目计划书.md)和[选型比较](docs/A-corpus-candidates.md)保留早期决策。最终语料固定为 `csc5051-guide-v1`。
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
│  │  └─ compare.html                    # 逐题对照，开发集另有 audit 文件
│  └─ c-results/                          # C 的正式产物
│     ├─ formal-v2-deepseek.jsonl.gz    # 200 条原始问答输出
│     ├─ formal-v2-scores.json.gz          # 自动评分主表数据和逐题记录
│     ├─ summary.csv                     # 两轮九组自动评测
│     └─ comparisons.json                # 配对分析、阶段变化和覆盖率
├─ evaluation/                            # 正式回归题集和评分入口
│  ├─ __init__.py                         # Python 包标记
│  ├─ holdout-v2.questions.json           # 批跑使用的 40 道题干
│  ├─ holdout-v2.gold.json                # 标准答案要点、证据和可答性
│  ├─ formal.py                           # 校验语料和题集，复算五组正式评分
│  ├─ run.py                              # 逐题评分规则和汇总逻辑
│  ├─ review.py                           # 校验完整批次并生成去掉配置标签的盲审材料
│  └─ paired.py                           # 复算草稿、审阅和引用修复的配对差异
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
├─ 资料/                                  # 提交材料及答辩稿、手册
│  ├─ D10-Defense.md / D10-Defense.pdf   # 中文口述稿、问答及英文讲稿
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

## 复算主表与在线重跑

离线校验用 `python -B -m scripts.verify_release`。两轮只需同一份 DeepSeek 官方密钥。在线重跑会产生费用，请使用新输出位置。

```powershell
$env:D10_API_PROVIDER = 'deepseek'
$env:PYTHONHASHSEED = '0'
python -B -m scripts.run_answer_experiments --questions evaluation/holdout-v2.questions.json --out formal-v2-new-run.jsonl
python -B -m evaluation.formal --predictions formal-v2-new-run.jsonl --report reproduced-scores.json
```

补充实验按[图实验命令](docs/GraphRAG-stage4.md)运行。新生成的答案可能有波动。

## 批跑校验、重试与续跑

新批次每行保存题集版本、题干 SHA-256 和配置 SHA-256。配置包括检索预设、规划参数、阶段提示词、服务商、模型和请求参数。正式评分还检查阶段顺序、模型与调用数、段落 ID、耗时及最终答案与中间记录的一致性。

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
