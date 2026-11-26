# P3 离线实验

生成器使用 `prototype/generation.py` 的规则式 reader，未调用 API。

## 实验一：原型检索与交接

| 题号 | 检索器 | 返回段落 | 状态 | 耗时 ms |
| --- | --- | --- | --- | --- |
| q1 | naive | P01,P02 | pass | 0.16 |
| q1 | improved | P02,P01 | pass | 0.52 |
| q1q | naive | — | missing_point | 0.01 |
| q1q | improved | P02,P01 | pass | 0.08 |

## 实验二：课程指南检索消融

| 配置 | Recall@5 | Hit@5 | 平均耗时 ms | 平均调用 |
| --- | --- | --- | --- | --- |
| V0 | 0.971 | 0.941 | 0.07 | 1.00 |
| V1 | 0.971 | 0.941 | 0.27 | 2.28 |
| V2 | 1.000 | 1.000 | 0.73 | 4.56 |

## 交接

组员可替换 `prototype/run.py` 中的 `generation.generate`，保持 `answer`、`claims`、`citations`、`abstained` 字段，即可接入真实模型。
