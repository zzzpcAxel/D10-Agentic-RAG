# D10 中文海报答辩稿
## 01 / 研究问题　指向海报顶部
老师、助教好，我是祝鹏程。我们想知道，如果检索系统能找齐更多证据，模型就一定能答对更多问题吗？
请看海报顶部。这里每一列都是一道需要跨段查资料的题。加上图检索以后，系统多找齐了三道题的证据，但这三道里，只有一道也通过了答案和引用检查。
## 02 / A 的工作　指向系统架构图左侧
我的队友申伊航负责语料和检索。他把课程项目指南整理成 367 段，每段都有固定编号。我们用同一批 40 道题，先让 BM25 按关键词找资料，再让模型作答，基线通过了 19 道。
遇到一句话里问两件事的情况，我们就拆开查。接着再按连续三个字符做一次匹配，把两路排名合并，选出前五段交给模型。这个版本叫 V2，通过了 21 道。
## 03 / B 的工作　指向审阅、修复和主实验表
我负责生成、审阅、引用修复和系统集成。审阅会检查漏答或多写的内容，引用修复只改出处和引用条目。加完这两步，V4 也通过了 21 道，但中位耗时从 0.62 秒增加到 1.60 秒。
## 04 / 图检索　指向知识图谱和第 29 题
我还测试了 GraphRAG。两轮实验都用 DeepSeek 官方接口。我们在补充实验里重新跑了一次 V2，再加一路图检索，得到 G4。
第 29 题问小规模项目能用哪些平台。V2 找到了一份资源清单，G4 又找到了明确写着 Kaggle 和 Colab 足够用于 B、F 赛道小项目的原文，这道题就通过了。但第 16 题多引了一条无关的截止日期，又丢了一分。
## 05 / 结论　指向补充实验表和底部二维码
所以在这轮实验中，V2 和 G4 都通过了 22 道。对这份指南，我们优先推荐更简单的 V2。要判断图检索有没有稳定优势，还需要新题和多次重复实验。下方是代码和演示入口，谢谢老师！
# 现场速讲与追问
## 时间紧时，直接用这一段
我们用 40 道课程指南问题，研究检索更全能否让答案更可靠。基线通过 19 道，拆题和双路检索后通过 21 道。加上审阅和引用修复也通过 21 道，但耗时增加了。
图检索让 14 道跨段题中证据齐全的题数从 8 道升到 11 道。新增的三道里，只有第 29 题也通过了评分。另一道单段题因额外引用丢分，所以图检索和同期基线都通过 22 道。综合质量和时间，我们推荐 V2。
## 如果 C 接着讲评测
刚才看到的是证据是否找齐。证据齐了，为什么有时仍然拿不到分？接下来请戚瑞汉用具体例子介绍评分规则和局限。
## 为什么两张表里的 V2 相差一题？
两轮都用官方 deepseek-flash，温度为 0，检索顺序逐题一致。两次独立生成中有 33 题正文逐字相同，37 题通过状态相同。第二轮多过第 12、16 题，少过第 23 题。评估 G4 时要用同期的 V2 作对照。
## 审阅和引用修复分别起了什么作用？
V3 和 V4 的审阅都使第 13 题失分。V4 修复改了 7 份引用，第 20 题因此得分。它删除了金标没列出的 P026，留下 P364。两段都支持回答，所以自动评分提高并不等于事实更准。
## 顶部明明有绿色加号，为什么总通过数持平？
顶部只画 14 道跨段题。G4 在跨段题多过第 29 题，但在单段题少过第 16 题。看全部 30 道可答题，证据找齐数从 20 增至 24。看全部 40 题，两组各过 22 道，配对检验 p = 1，不能证明两者等效。
## 自动评分和人工判断一致吗？
新一轮没有重新做人工盲审。第 23 题里，V2 和 G4 把月份写成 November，标题组写成 Nov.，日期含义一样，但评分器只接受缩写。我们报告的是按固定规则计算的通过率。
# D10 poster talk
## Opening
Hi, I'm Pengcheng Zhu. If we find more of the evidence a question needs, will we also get more answers right? Each column at the top is a question that needs multiple passages. Graph retrieval found all the evidence for three more questions. Only one of those three also passed.
## Retrieval
My teammate Yihang Shen split our course guide into 367 numbered passages. We tested 40 questions. Our BM25 baseline passed 19. We then split compound questions, added character matching and combined the rankings. We sent the top five passages to the model. This version, V2, passed 21.
## Generation
I built the generation and review stages. The critic checked the answer, and a final step checked the citations. With both steps, V4 still passed 21 questions. Median latency rose from 0.62 to 1.60 seconds.
## Graph search
We used the official DeepSeek API throughout and ran V2 again as a control for graph search. On question 29, V2 found a list of computing resources. The graph hybrid, G4, also found the passage confirming that Kaggle and Colab were enough for small projects in Tracks B and F. That gained one pass. An extra deadline citation on question 16 cost one pass.
## Conclusion
G4 and its V2 control each passed 22 questions. For this guide, we recommend V2. We would need fresh questions and repeated runs to establish a reliable advantage for graph retrieval. Thank you.
## Optional handoff
Ruihan, could you show us how the scorer checks an answer and where it can miss a valid one?