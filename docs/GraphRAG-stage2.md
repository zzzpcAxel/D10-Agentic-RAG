# GraphRAG 第二阶段 · 课程指南知识图谱

2026-12-13　|　csc5051-guide-v1　|　feat/graphrag

[打开离线图谱](../eval/graph-stage2/output/explorer.html) · [阅读全部社区报告](../eval/graph-stage2/output/community-reports.md) · [查看统计](../eval/graph-stage2/output/stats.json)

下载后在浏览器中打开 explorer.html 即可使用。默认显示包含 D10 的 C0027。左侧输入英文关键词、P022 或社区编号，点击实体查看相邻节点和关系，点击方括号编号核对原文。图中展示所选节点最多 10 条邻接关系，其余列在详情中。报告为模型生成，引用的事实需对照原文确认。

## 数据和边界

| 产物 | 实测 |
| --- | --- |
| 版本校验 | 使用原始 367 段，全部保留原编号，均关联到社区 |
| 抽取 | 4,473 条实体记录，4,075 条有效关系记录，含本地规范化与日期补充 |
| 合并 | 3,701 个实体、4,033 条有向关系。41 个无边实体保留在实体表中，未强行分入社区 |
| 层级 | 191 个一级社区、179 个子社区，每个社区均有报告 |
| 报告 | 1,546 条发现，逐条检查了引用存在且属于该社区的来源范围 |
| 向量 | 实体、原段、社区报告分别为 3,701、367、370 条，384 维 |
| 直接引用 | 361 个不同段落。P004、P054、P134、P311、P323、P365 已入图，报告未直接引用 |

调用微软 GraphRAG 3.3.0 的 GraphExtractor、cluster_graph 和 CommunityReportsExtractor，采用本项目的课程提示词、DeepSeek 适配器、来源合并与向量导出。没有执行默认 CLI 的整套工作流。原始语料未改变，未运行 Local Search、Global Search 或 V0–V4 留出题。不能据此推断回答得分提高。

每段独立抽取，温度 0，关闭思考，最多 3,072 输出 tokens，额外补抽轮数为 0。若首轮没有可用关系或遇到截断则尝试简短版本。重名实体按规范化标题合并，类型取多数，描述逐条带来源保留。合并同向同名端点的关系时累加权重。聚类时汇总无向权重，Leiden seed 5051、max_cluster_size 60、use_lcc=False。报告依据社区实体和原文撰写。社区命名、评级和关联属于模型判断，未进行全量人工语义审查。同名概念误合并、近义术语分散和跨主题聚类仍可能发生。

### 三类问题复核

1. **日期别名**。统一英文月份、缩写和日期写法。日期同时出现在原文和实体描述时可补充日期节点。P022 的 November 20 和 P355 的 Nov. 20 已共同指向 NOVEMBER 20。其他类型的实体别名未全面消歧。
2. **规则与例外**。抽取提示要求每条描述保留建议、可选、例外和适用范围。P026 与 P364 保留通知教学团队可例外的条件。C0269 可对照这两段。P027 的两三人仍是建议，P210 和 C0027 保留尽可能匹配延迟的限制。
3. **问题与结论**。四处 FAQ 末尾的问句先与下一段答案对齐，两段均可追溯。P360 的问句不再产生独立肯定关系，P361 和 C0337 明确提到可证伪的主张与至少一项自己完成的测量。研究问题类段落的描述另加开放问题标签。FAQ 的来源映射按上下文保留相邻段，不能将每个段号单独视为充分证据。

首轮优化复用原 20 段试跑，随后扩展到 367 段。全库解析时按原文字面匹配补回 21 个缺少声明的关系端点。排除 12 条自环和一条无法在原文直接匹配的悬空关系（P314）。被排除项保留在 extraction.json 的 dropped 字段。格式与编号验证只能排除结构性错误。

## 用量

| 环节 | 已记录响应 | 输入缓存命中 | 输入未命中 | 输出 | 总 tokens | 估算人民币 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 抽取及复测 | 377 | 115,712 | 75,712 | 328,971 | 520,395 | 1.39391024 |
| 社区报告 | 372 | 4,352 | 326,496 | 148,543 | 479,391 | 0.92075504 |
| 合计 | 749 | 120,064 | 402,208 | 477,514 | 999,786 | 2.31466528 |

DeepSeek 官方 deepseek-flash，按[公开定价](https://api-docs.deepseek.com/zh-cn/quick_start/pricing/)和 2026-12-13 周日空闲时段单价计算。每百万 tokens 缓存命中输入 0.02 元、未命中输入 1 元、输出 4 元。含优化后复测及保存的重试响应，不含前一阶段。服务端有过 522 超时，无 usage 的请求未计。实际扣款以账单为准。向量模型在本地运行。

## 目录与回放

- eval/graph-stage2/units.json 同时保留原文和 FAQ 对齐后的输入。extraction.json 按段保存抽取结果。graph.json 包含实体、关系、社区。reports.json 保存报告、引用及请求散列。
- output 下有六张按 GraphRAG 3.3.0 列名导出的 Parquet 表、一份 Markdown 汇编、浏览页和 vectors.npz。NumPy 文件的 entities、text_units、community_reports 矩阵分别配有同名加 _ids 后缀的 ID 数组。行向量取 CLS 后归一化，最长 512 tokens。text_units 表的 n_tokens 使用本地 BGE 分词器。后续接官方查询仍需接向量库和检索适配层。
- cache.zip 仅包含本阶段抽取与报告的应答缓存、参数散列和使用记录。未包含 API Key。压缩包中的文件需解压到下面指定目录。不要把未验证的外部缓存用于本项目。

使用 Python 3.12 隔离环境，安装 graphrag==3.3.0。以下 PowerShell 命令在仓库根目录执行。默认缺少缓存即停止，不会调用付费模型。

~~~powershell
$dir = Join-Path $env:TEMP ('d10-graph-' + [guid]::NewGuid())
Expand-Archive -LiteralPath eval/graph-stage2/cache.zip -DestinationPath $dir
python -B -X utf8 -m scripts.build_graph extract --out $dir
python -B -X utf8 -m scripts.build_graph compile --out $dir
python -B -X utf8 -m scripts.build_graph report --out $dir
python -B -X utf8 -m unittest discover
~~~

重新生成向量与可视化需要本地 [BGE 英文量化模型](https://huggingface.co/Xenova/bge-small-en-v1.5/tree/ea104dacec62c0de699686887e3f920caeb4f3e3)。把 tokenizer.json 与 onnx/model_quantized.onnx 放在同一目录，使用 onnxruntime 1.32.0、numpy 2.5.5、tokenizers 0.23.3。将模型目录传给 `python -B -X utf8 -m scripts.export_graph --out $dir --weights <模型目录>`。现成浏览页和向量文件可直接使用。

只有显式给 extract 或 report 加上 `--run` 才会为缺失的请求调用官方接口并可能计费。使用独立输出目录，避免覆盖已有快照。
