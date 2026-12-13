# 第三阶段 · GraphRAG 与 V2 开发集对照

2026-12-13　|　csc5051-guide-v1　|　dev-v1　|　DeepSeek 官方 deepseek-flash

[打开逐题对照](../eval/graph-stage3/compare.html) · [复核 CSV](../eval/graph-stage3/audit.csv) · [机器评分](../eval/graph-stage3/scores.json)

## 结论

Global 在项目编号题上解决了 V2 的几次拒答，代价是消耗更多上下文和时间。G4 给出了最好的检索排名，但最终回答并未同步改善。建议保留 V2，单独考虑给输入增加原有章节标题。标题对照是看到失败案例后增加的诊断试验，不能混入既有正式主表。

## 端到端结果

每组均使用相同的 18 题（17 道可答、1 道不可答），生成前没有传入题目金标、答案要点或支持段落标签。每题每组调用一次完整流程。全程未使用 40 道正式留出题。三种主要方法按题轮换次序，G3 与 G4 另行轮换，标题诊断最后执行。未匹配推理成本或延迟，未做多种子统计。

| 配置 | 明确答全 /18 | 有保留 | 标注引用齐全 /17 | 中位数 / P95 秒 | API 请求 | tokens | 估算元 |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| V2 | 12 | 0 | 15 | 0.73 / 1.54 | 18 | 16,793 | 0.0222 |
| Local Search | 10 | 0 | 10 | 0.86 / 1.17 | 18 | 68,505 | 0.0669 |
| Global Search | 14 | 2 | 15 | 2.42 / 3.21 | 179 | 2,135,230 | 0.2321 |
| G3 | 12 | 0 | 14 | 0.93 / 1.24 | 18 | 17,187 | 0.0180 |
| G4 | 12 | 0 | 13 | 0.86 / 1.31 | 18 | 16,511 | 0.0134 |
| V2 + 章节标题（事后诊断） | 15 | 0 | 16 | 0.74 / 1.06 | 18 | 19,360 | 0.0224 |

**复核口径**　Codex 根据原有开发题 points 的含义逐题阅读，接受双语改写。主答案须覆盖标注要点并且直接回答，附有对应来源。明确否认能作答、缺条件或把不同适用范围混用的回答不能记作明确答全。不可答题按项目接口要求同时满足 abstained=true 且引用为空。此为非盲、事后的 AI 复核，无独立人工裁决，和正式评测的自动词面通过率不可互换。复核理由和每条输出的 SHA-256 保存在 audit.json。

**有保留**　Global 在 dev-05 正确给出 55/10/45，却把竞赛项目专属的 P282 评分说明泛化了。dev-12 给出了单人规则和规模，但开头又表示证据没有直接涉及。如果只看核心信息，将两题都计入时为 16/18。本报告保守按 14/18。其他边界案例也需组员复核，例如 dev-14 列出了工具却不确认推荐关系，以及 dev-15 文字称未知却仍附项目分值。不要据此把一两题差距解释为稳定优势。

**标注引用齐全**　仅计 17 道可答题。要求没有拒答，答案 citations 和该次模型可见证据均包含题目所有 support_ids。Global 只认同一 map 批次的报告中实际出现、并传到最终汇总的段号。未出现引用模型不可见段号的情况。此项衡量编号覆盖，无法证明每条 claim 语义正确。Global 的报告文本与原文之间仍可能有信息损失。

**成本**　共 269 个成功请求，2,273,586 tokens。按 12 月 13 日周日[官方定价](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)和返回 usage 估算约 0.375 元，未进行账单核对，不含建图成本。Global 有 1,967,488 个输入 tokens 命中缓存。若其输入完全不命中缓存，同一空闲时段约需 2.16 元。不同轮次的缓存状态也影响 G3、G4 的费用。耗时从单题检索到回答解析，含网络和并发等待，排除环境加载、构图和预热。离线回放不会替换原始实测耗时。

## 检索结果

| 原文检索 | Hit@5 | Recall@5 | MRR@5 | nDCG@5 |
| --- | ---: | ---: | ---: | ---: |
| V2（BM25 + char3） | 17/17 | 1.000 | 0.902 | 0.928 |
| Local 单独使用 | 11/17 | 0.676 | 0.593 | 0.594 |
| G3（BM25 + Local） | 17/17 | 1.000 | 0.897 | 0.924 |
| G4（BM25 + char3 + Local） | 17/17 | 1.000 | 0.924 | 0.946 |

Hit 要求前五条同时找到全部标注段。Local 的排名取官方 Sources 表前五，端到端回答可利用完整 Local 上下文（3–17 段及图信息）。Global 汇总报告，没有与 V2 同义的原文排名。G3、G4 在 V2 的每个规划子查询上取 Local 的 Sources 作为检索信号，加权 RRF 分别为 1/0.6 和 1/0.6/0.6，保留 V2 的前五段与生成接口。G4 在 dev-09 把第一条金标从第 2 提到第 1，却在 dev-07 从第 3 降到第 5。MRR 的净变化来自这两道题。

## 如何解释差异

- dev-07 至 dev-09 的编号只出现在章节标题中。V2 传给模型的正文包含答案但缺少编号，导致回避或拒答。Global 的报告保留了 D9、D10 的主题。只在 V2 的证据对象中增加 section，三题就都答全，18 题原文顺序逐一相同。不能把全部提升归因于图结构。
- dev-13 指定了研究手册。Local 和 Global 引用了 P031 和 P015 的另一个预算口径，V2 命中 P354。dev-16 至 dev-18 的中文问题在 Local 均未命中，当前英文 BGE 和未做双语扩展可能影响结果，但只有三题。
- dev-15 的两种官方搜索都正确拒答。V2 系列文字承认未知但把项目分值作为补充，拒答字段和引用未满足协议。dev-18 的“多检索器配置”与 P210 文字存在歧义，全部配置均未按标注意图答全。保留原题和原分母。
- 6 组共享同一官方模型和温度 0、关闭思考、单请求输出上限 1,024。使用微软 GraphRAG 3.3.0 的 LocalSearch、GlobalSearch 与官方上下文构造器，模型接口、输出格式和段号提示由项目适配。Local 使用第二阶段 3,701 条 BGE 实体向量精确余弦检索，6,000 BGE tokens 上下文预算。出现超预算时官方构造器回退到能放下的上下文。所有生成请求均正常结束。
- Global 固定遍历 346 个叶社区的完整报告，避免同一分支父子报告重复。每题 9 批并行 map，最多一次 reduce。dev-15 无相关点，官方流程直接返回无数据回答。先前正式实验使用硅基流动，此处同批重跑的 V2 属于开发集基线。

## 离线复核

仓库根目录执行 `python -B -X utf8 -m unittest discover` 即可核对原始回答、排名、评分和复核快照。使用 Windows PowerShell、Python 3.12 和第二阶段的独立环境及模型目录，以下命令可从缓存重放。将 $weights 指向[第二阶段说明](GraphRAG-stage2.md)中的 BGE 文件目录。

~~~powershell
$env:PYTHONHASHSEED = '0'
$env:LITELLM_LOCAL_MODEL_COST_MAP = 'True'
$d = Join-Path $env:TEMP ('d10-query-' + [guid]::NewGuid())
Copy-Item -LiteralPath eval/graph-stage3 -Destination $d -Recurse
Expand-Archive -LiteralPath "$d/cache.zip" -DestinationPath $d
python -B -X utf8 -m scripts.graph_dev --weights $weights --out $d
python -B -X utf8 -m scripts.graph_dev --weights $weights --out $d --hybrids
python -B -X utf8 -m scripts.graph_heading_control --out $d
python -B -X utf8 -m scripts.graph_retrieval --weights $weights --out $d
python -B -X utf8 -m scripts.score_graph_dev --out $d
~~~

只有加 --run 才会调用付费接口。重新实跑请用新空目录，按顺序执行上述 Python 命令，前三条添加 --run，后两条原样运行。scores.json 复算客观指标，audit.json 仅适用于已保存的回答。原有生成逻辑和五组正式实验没有被更改。