# D10-Agentic-RAG

CSC5051 D10 course project: Agentic RAG with a regression suite.

## 正式项目

课题是比较经典 RAG 与查询规划、检索器集成、草稿审阅和引用修复，并在版本化语料与标注题集上进行消融实验。正式应用领域、语料和模型由小组共同确定。开发时以小组确认的计划书和当前 GitHub Issue 为准，从正式语料的一道试题开始搭建基线。

分工、交接字段和开工指令见 [D10 项目计划书](D10-Agentic-RAG-项目计划书.md)。

正式语料已定为课程指南 `csc5051-guide-v1`：`final-project.html`，367 段，页面修订 `updated Nov. 13th, 2026`，快照哈希固定在 `corpus/sources.json`。验证方式见 [docs/A-handoff.md](docs/A-handoff.md)。

当前进度与交接说明：

- [docs/A-handoff.md](docs/A-handoff.md)：A 侧语料与检索，含结果、给 B/C 的接法、复现命令、局限
- [docs/A-corpus-candidates.md](docs/A-corpus-candidates.md)：候选语料四源实测，待组内选定

## 海报问答演示

`examples/poster_qa/` 是独立的入门示例，帮助组员和 AI 助手理解怎样把检索证据、带引用的答案和评分结果接起来。这里的海报题、课程指南摘要和规则评分只用于演示。正式实现、语料和评测题使用各自的项目目录。日常开发根据正式任务的 Issue 编写代码，演示目录用于走读和演示。

在仓库根目录用 Python 3.10 或更新版本运行，无需第三方包或 API Key。

```shell
python -B -m examples.poster_qa.run
```

输出依次展示正确引用、引用错段和少找到一段。加 `--json` 可查看对应的证据、答案和评分数据结构。
