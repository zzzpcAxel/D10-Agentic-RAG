# D10-Agentic-RAG

CSC5051 D10 course project: Agentic RAG with a regression suite.

## 正式项目

课题是比较经典 RAG 与查询规划、检索器集成、草稿审阅和引用修复，并在版本化语料与标注题集上进行消融实验。正式实验以课程指南为语料，使用 40 道冻结题、五组配置和同一模型。V2 的自动通过数最高，为 22/40，V0 为 19/40。

分工、交接字段和开工指令见 [D10 项目计划书](D10-Agentic-RAG-项目计划书.md)。

正式语料已定为课程指南 `csc5051-guide-v1`：`final-project.html`，367 段，页面修订 `updated Nov. 13th, 2026`，快照哈希固定在 `corpus/sources.json`。验证方式见 [docs/A-handoff.md](docs/A-handoff.md)。

当前进度与交接说明：

- [docs/A-handoff.md](docs/A-handoff.md)：A 侧语料与检索，含结果、给 B/C 的接法、复现命令、局限
- [B 的交接说明](docs/B-handoff.md)记录生成与集成的接入约定、改动和验证结果。
- [C 的交接说明](docs/C-handoff.md)记录冻结题集、正式实验与盲审结果。
- [候选语料比较](docs/A-corpus-candidates.md)记录四种候选语料的实测结果和选型依据。

正式项目在仓库根目录用 Python 3.10 或更新版本运行，仅使用 Python 标准库。离线评分在 Windows 的 Python 3.12.7 上验证。以下命令使用 `python`，macOS/Linux 若使用 `python3`，替换命令名即可。

## GraphRAG 开发集试验

本分支提供独立的检索试验，正式 V0–V4 配置、40 道留出题与主结果表保持原样。只有本节需要额外依赖。以下 PowerShell 命令在仓库根目录执行，使用 Python 3.12。首次安装依赖和 NLTK 资源需要联网，之后可离线运行，无需 API Key。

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

## 仓库结构

`rag/` 放正式问答代码，`scripts/` 提供运行命令，`corpus/` 固定来源和证据段落，`evaluation/` 保存冻结题集和评分脚本，`eval/` 保存开发题及逐题输出。带时间戳的重复产物按文件名模式列出。

```text
D10-Agentic-RAG/
├─ README.md                              # 项目总览、运行入口和复现步骤
├─ D10-Agentic-RAG-项目计划书.md            # 三人分工、接口、实验设计、里程碑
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
│  │  ├─ 20261126-*.json                 # A 的历史逐题检索数据和指标
│  │  ├─ 20261126-*.md                   # 对应的人读版检索报告
│  │  └─ latest.md                        # 上述历史检索实验最近一轮的汇总
│  ├─ b-check/generation/                 # B 的真实模型试跑结果
│  │  ├─ dev-03-v0-deepseek-flash-*.json  # V0 的单题真实试跑记录
│  │  └─ dev-03-dev-15-v0-v4-*.jsonl        # 五组真实试跑，两轮各一份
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
│  └─ C-handoff.md                       # C 的数据、评分和模型接入说明
├─ handoff/                               # 可直接用于联调的证据与校验记录
│  ├─ dev-03-v0.json                     # dev-03 的问题、证据和标准答案
│  ├─ dev-03-v0.md                       # 同一证据包的可读版
│  ├─ passage_trace.json                 # 367 段证据的原文定位记录
│  └─ passage_trace.md                   # 原文定位和校验汇总
└─ logs/                                  # 历史检索日志
   └─ experiment-*.jsonl                 # A 的历史检索日志，记录子查询、排名和耗时
```

A 的检索实验从 [`run_experiments.py`](scripts/run_experiments.py) 启动。B 的完整问答实验从 [`run_answer_experiments.py`](scripts/run_answer_experiments.py) 启动，将逐题答案、引用、耗时和用量写成 JSONL。C 联调可先对照 [B 的交接说明](docs/B-handoff.md) 和其中的试跑结果，正式评测用 `--questions` 传入冻结的回归题集。

## A 部分：课程指南语料与检索

正式语料是课程指南页面 `final-project.html`。抓取、清洗、固定版本和回查原文的入口如下：

```shell
python3 -B -m scripts.fetch_corpus       # 首次抓取，已有快照时跳过
python3 -B -m scripts.build_corpus       # HTML 清洗并生成 corpus/v1
python3 -B -m scripts.build_corpus --verify
python3 -B -m scripts.verify_passages
```

默认检索入口会返回带 `passage_id`、原文、来源 URL 和语料版本的证据，可用 `--json` 交给生成和评测模块：

```shell
python3 -B -m rag.cli --question "课程报告需要包含哪些内容？" --config v2 --json
python3 -B -m scripts.export_handoff --question-id dev-03 --config v0
```

## B 部分 · DeepSeek 问答与批量实验

将密钥存到用户目录下的 `~/.d10-agentic-rag/deepseek-api-key.txt`，或设置 `DEEPSEEK_API_KEY` 环境变量。然后从仓库根目录运行一条课程指南开发题。命令用 BM25 检索证据，再通过 DeepSeek 官方 API 调用一次 `deepseek-flash`。当前文档标注的模型版本为 DeepSeek-V4.1-Flash-1017。 [DeepSeek 模型文档](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)

```shell
python -B -m rag.cli --config v0 --generate --question-id dev-03 --question "When is the poster due, and when is the final report due?"
```

输出为带答案、逐条引用、语料版本和端到端耗时的 JSON。设置、评测字段和验证进度见 [B 的交接说明](docs/B-handoff.md)。

使用同一批量入口运行五种配置。V1 增加查询规划，V2 增加检索器，V3 增加草稿审阅，V4 增加引用修复。每个题目与配置组合输出一行 JSONL，包含各阶段耗时、调用次数和 token 用量。

```shell
python -B -m scripts.run_answer_experiments --question-id dev-03 --question-id dev-15 --out eval/b-check/generation/dev-smoke.jsonl
```

使用 `--questions` 指定 C 冻结的题集文件，`--out` 使用新文件名。批跑会校验题集和语料版本。

## 正式消融复现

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
python3 -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3 --out-dir eval/b-check/retrieval --log eval/b-check/retrieval.jsonl
```
