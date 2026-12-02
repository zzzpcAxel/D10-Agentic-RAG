# C 交接 · 评测与实验

冻结题集为 `holdout-v2`，语料为 `csc5051-guide-v1`。40 题 × V0–V4 共 200 条，全部运行成功。使用硅基流动的 DeepSeek-V4.1-Flash，共 320 次模型调用，总计 302,114 tokens。

- [正式实验主表](../eval/c-results/formal-v2-summary.txt)、[18 条盲审小结](../eval/c-results/formal-v2-blind-summary.txt)及[报告正文](../eval/c-results/C-report-final.txt)。
- [冻结题集及证据标注](../evaluation/holdout-v2.gold.json)与[仅题干输入](../evaluation/holdout-v2.questions.json)。
- 原始 JSONL 与逐题评分在 `eval/c-results/`，以 gzip 压缩。盲审抽查用于说明评分局限，自动指标不等同于人工语义指标。

## API 配置

沿用 B 的本机配置方式。默认走 DeepSeek 官方 API，优先读取 `DEEPSEEK_API_KEY`，否则读取 `~/.d10-agentic-rag/deepseek-api-key.txt`。设置 `D10_API_PROVIDER=siliconflow` 会改用硅基流动，分别读取 `SILICONFLOW_API_KEY` 或 `~/.d10-agentic-rag/siliconflow-api-key.txt`。各自把密钥保存在本机。仓库和结果文件只记录服务商与模型参数。

## 离线复评

以下命令不调用 API。报告输出路径须尚不存在。

```sh
gzip -dc eval/c-results/formal-v2-siliconflow.jsonl.gz > /tmp/d10-holdout-v2-run.jsonl
python3 -B -m evaluation.formal --gold evaluation/holdout-v2.gold.json \
  --predictions /tmp/d10-holdout-v2-run.jsonl --report /tmp/d10-holdout-v2-scores.json
```

若确实需要重跑，使用支持 `holdout-v2` 的相同语料、模型和设置。完整批次约有 320 次推理请求，会产生 API 用量。

```sh
D10_API_PROVIDER=siliconflow python3 -B -m scripts.run_answer_experiments \
  --questions evaluation/holdout-v2.questions.json --out eval/c-results/new-run.jsonl
```
