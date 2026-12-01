# D10-Agentic-RAG

CSC5051 D10 course project: Agentic RAG with a regression suite.

## 正式项目

课题是比较经典 RAG 与查询规划、检索器集成、草稿审阅和引用修复，并在版本化语料与标注题集上进行消融实验。正式应用领域、语料和模型由小组共同确定。开发时以小组确认的计划书和当前 GitHub Issue 为准，从正式语料的一道试题开始搭建基线。

分工、交接字段和开工指令见 [D10 项目计划书](D10-Agentic-RAG-项目计划书.md)。

正式语料已定为课程指南 `csc5051-guide-v1`：`final-project.html`，367 段，页面修订 `updated Nov. 13th, 2026`，快照哈希固定在 `corpus/sources.json`。验证方式见 [docs/A-handoff.md](docs/A-handoff.md)。

当前进度与交接说明：

- [docs/A-handoff.md](docs/A-handoff.md)：A 侧语料与检索，含结果、给 B/C 的接法、复现命令、局限
- [B 的交接说明](docs/B-handoff.md)记录生成与集成的接入约定、改动和验证结果。
- [候选语料比较](docs/A-corpus-candidates.md)记录四种候选语料的实测结果和选型依据。

在仓库根目录用 Python 3.10 或更新版本运行。Windows 使用 `python`，macOS/Linux 可使用 `python3`。

## 仓库结构

`rag/` 放正式问答代码，`scripts/` 提供复现命令，`corpus/` 固定来源和证据段落，`eval/` 保存题集及逐题输出。带时间戳的重复产物按文件名模式列出。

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
│  └─ b-check/generation/                 # B 的真实模型试跑结果
│     ├─ dev-03-v0-deepseek-flash-*.json  # V0 的单题真实试跑记录
│     └─ dev-03-dev-15-v0-v4-*.jsonl        # 五组真实试跑，两轮各一份
├─ docs/                                  # 项目成员的说明文档
│  ├─ A-corpus-candidates.md             # 候选语料比较和选型依据
│  ├─ A-handoff.md                       # A 的语料、检索和证据交接说明
│  └─ B-handoff.md                       # B 的实现记录、验收结果和给 C 的复跑方法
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

## 检索消融复现

`scripts.run_experiments` 用开发题比较 V0、V1、V2，三组统一使用 RRF。题集的 `corpus_version` 须与加载的语料一致。命令生成逐题 JSON、Markdown 汇总和检索日志。

```shell
python3 -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3 --out-dir eval/b-check/retrieval --log eval/b-check/retrieval.jsonl
```
