# A 交接：语料与检索

分支 `feat/a-corpus-baseline`　语料 `csc5051-guide-v1`　更新 2026-11-26

## 语料

| 项 | 值 |
| --- | --- |
| 来源 | `https://nlp-course-cuhksz.github.io/final-project.html` |
| 快照 | `corpus/raw/final-project.html`，sha256 `e94d9637…` |
| 页面修订 | `updated Nov. 13th, 2026` |
| 段落 | 367 段，173,237 字符，每段 140–700 字符 |

两条自检：

```bash
python -B -m scripts.build_corpus --verify   # 367 段与 manifest 一致
python -B -m scripts.verify_passages         # 367/367 段能在快照中定位原文
```

冻结后不再改 `corpus/v1`。页面改版时切 `csc5051-guide-v2`。

## 检索结果

18 道开发题，17 道可答，top_k=5。指标只算可答题；耗时只含检索，不含生成。

| 配置 | Recall@5 | Hit@5 | MRR@5 | 平均耗时 |
| --- | --- | --- | --- | --- |
| V0 单次检索 | 0.971 | 0.941 | 0.941 | 0.14 ms |
| V1 拆题 | 0.971 | 0.941 | 0.814 | 0.29 ms |
| V2 拆题 + 双检索器 | 1.000 | 1.000 | 0.809 | 1.31 ms |

V2 完整召回全部 17 道题，逐题结果见 `eval/results/20261126-050358.md`。

V1 只差一道跨段题：拆题后两个子查询各自都能拿到所需段落，但融合时每组只保留首位，第二个要点被挤掉。V2 的两路检索器都返回了这段，融合分翻倍后进前 5。这条可以写进消融表。

## 给 B：接生成

证据包在 `handoff/dev-03-v0.json`，每题一份：

```json
{
  "question_id": "dev-03",
  "corpus_version": "csc5051-guide-v1",
  "retrieved_ids": ["P023", "P022", "P282", "P291", "P355"],
  "evidence": [
    {
      "passage_id": "P023",
      "text": "December 25, 23:59 | Final report due …",
      "source_url": "https://nlp-course-cuhksz.github.io/final-project.html#schedule",
      "corpus_version": "csc5051-guide-v1",
      "score": 32.6
    }
  ]
}
```

生成时只引用 `evidence[]` 里的 `passage_id`。列表里有干扰段（`P282`、`P291`、`P355`），引用它们会被判错引。

按计划书 §3 返回：`question_id`、`answer`、`citations[{claim, passage_id}]`、`retrieved_ids`、`abstained`、`latency_ms`、`status`。

## 给 C：评分与实验

同一份 JSON 末尾带 `gold`：

```json
"gold": {
  "answerable": true,
  "support_ids": ["P022", "P023"],
  "points": [{"point_id": "poster_due", "expect_contains": ["December 17", "17:00"]}]
}
```

批量记录在 `eval/results/*.json` 的 `runs[].records[]`，每题带 `retrieved`、`recall`、`hit`、`mrr`、`ndcg`、`latency_ms`、`calls`。

`eval/dev_questions.json` 是 A 起草的 18 道开发题，正式题集由你定稿。

## 复现

```bash
python -B -m scripts.build_corpus --verify
python -B -m scripts.verify_passages
python -B -m scripts.run_experiments --configs v0,v1,v2 --top-k 5 --repeat 3
python -B -m scripts.export_handoff --question-id dev-03 --config v0
python -B -m scripts.export_batch
python -B -m rag.cli --question "When is the poster due?" --config v2
```

检索无随机性，同代码重跑逐题结果一致。

## 局限

1. 只验证了一套语料，跨语料泛化未知。
2. 停用词表、中英术语表、英文同义词表都是手工维护，换语料要重做。
3. 参数在 18 道开发题上定，正式题集上需复核，防止过拟合。
4. 耗时不含生成，端到端延迟要等 B 接入后测。
5. 未实现拒答判定，不可答题目前只记录检索结果。

## 状态

- 语料已定为 `csc5051-guide-v1`（组内 2026-11-27 确认），不再改动。
- 分支 `feat/a-corpus-baseline` 尚未推送。
