# 段落可回查性核验 · `csc5051-guide-v1`

- 段落总数：367，在冻结快照中定位成功：367
- 定位失败：无
- 锚点缺失：无
- 偏移量坐标系：`rag.ingest.node_text(parse_dom(raw_html))`，可由 `python -B -m scripts.verify_passages` 复算

## 快照

| source_id | 文件 | sha256 | URL |
| --- | --- | --- | --- |
| course-guide | `corpus/raw/final-project.html` | `e94d963732c54a11…` | https://nlp-course-cuhksz.github.io/final-project.html |

## 核验记录（前 20 段）

| passage_id | 章节 | 偏移 | 匹配方式 | 锚点 | 哈希 |
| --- | --- | --- | --- | --- | --- |
| P001 | question | 981 | exact | ✅ | ✅ |
| P002 | question | 1485 | exact | ✅ | ✅ |
| P003 | question | 2314 | exact | ✅ | ✅ |
| P004 | question | 2648 | exact | ✅ | ✅ |
| P005 | question | 2953 | exact | ✅ | ✅ |
| P006 | question | 3281 | exact | ✅ | ✅ |
| P007 | question | 3589 | exact | ✅ | ✅ |
| P008 | question | 3829 | exact | ✅ | ✅ |
| P009 | question | 4082 | exact | ✅ | ✅ |
| P010 | question | 4300 | exact | ✅ | ✅ |
| P011 | question | 4590 | exact | ✅ | ✅ |
| P012 | question | 5260 | exact | ✅ | ✅ |
| P013 | question | 5836 | exact | ✅ | ✅ |
| P014 | question | 6154 | exact | ✅ | ✅ |
| P015 | question | 6792 | exact | ✅ | ✅ |
| P016 | question | 6998 | exact | ✅ | ✅ |
| P017 | question | 7194 | exact | ✅ | ✅ |
| P018 | question | 7362 | exact | ✅ | ✅ |
| P019 | question | 7566 | exact | ✅ | ✅ |
| P020 | question | 7699 | exact | ✅ | ✅ |

完整记录见 `handoff/passage_trace.json`（367 段）。
