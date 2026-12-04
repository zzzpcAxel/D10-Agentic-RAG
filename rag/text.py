"""Text handling for retrieval: normalise, tokenise, expand, split.

The corpus is English prose written for a course page; the people asking
questions write Chinese, English, or both.  A zero-dependency pipeline cannot
call a segmenter or an embedding model, so this module does the three cheap
things that recover most of the recall:

1. **Normalise** (NFKC, lower case, unify quotes/dashes) so that "ＲＡＧ" and
   "rag" are the same term.
2. **Tokenise Chinese as character bigrams** -- no dictionary needed, and it
   keeps "海报" / "截止" as units without a segmenter.  Latin text becomes words
   with a light suffix strip ("presentations" -> "presentation").
3. **Expand a hand-written bilingual glossary** so a Chinese question can match
   English passages ("海报" -> "poster", "截止" -> "due/deadline").  This is a
   deliberate, documented limitation: the glossary covers the course-guide
   vocabulary, not general Chinese.

Stdlib only.
"""

from __future__ import annotations

import re
import unicodedata

# --------------------------------------------------------------------------- #
# normalisation
# --------------------------------------------------------------------------- #

_TRANSLATE = str.maketrans({
    "\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"',
    "\u2013": "-", "\u2014": "-", "\u2212": "-", "\u00a0": " ",
})


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = text.translate(_TRANSLATE)
    text = re.sub(r"\s+", " ", text)
    return text.strip().lower()


# --------------------------------------------------------------------------- #
# tokenisation
# --------------------------------------------------------------------------- #

EN_STOPWORDS = frozenset("""
a an and are as at be been being both but by can could did do does doing for from
had has have how i if in into is it its may might must my no not of on or our out
should so than that the their them then there these they this those to up us was we
were what when where which who why will with would you your
""".split())

# Light verbs: grammatical glue, not topics.  "What must the report *contain*"
# and "which statements must it *include*" carry their meaning in the nouns; the
# verb only marks that a list is expected.  Left in the index they dominate the
# ranking (rare enough to carry high IDF, but saying nothing about the answer),
# which is exactly how a passage about a *budget* outranks the passage that lists
# the report's required sections.
LIGHT_VERBS = frozenset("""
contain contains containing include includes including cover covers covering
list lists listing mean means meaning say says saying describe describes described
""".split())

ZH_STOPWORDS = frozenset("""
的 了 吗 呢 吧 啊 是 有 和 与 在 我 你 他 她 它 这 那 就 都 也 很 最 要 会 能 把 被
一个 什么 怎么 哪些 多少 请问 一下 可以 需要 应该 是否
""".split())

_LATIN_WORD = re.compile(r"[a-z0-9]+(?:[.\-_+][a-z0-9]+)*")
_CJK_RUN = re.compile(r"[\u4e00-\u9fff]+")

_SUFFIXES = ("ations", "ation", "ings", "ing", "ies", "ied", "es", "ed", "s")


PREFIX_LEN = 7


def stem(word: str) -> str:
    """Prefix-fold long words so inflection does not split a term.

    "deliverable" / "deliverables" / "deliver" all collapse to "deliver"; a
    suffix-stripping stemmer gets this wrong unless it knows the word class, and
    a full Porter stemmer is more code than this corpus rewards.
    """
    if word.isdigit():
        return word
    return word if len(word) <= PREFIX_LEN else word[:PREFIX_LEN]


def tokenize(text: str) -> list[str]:
    """Latin words (stemmed) + Chinese character bigrams, stop-words removed."""
    text = normalize(text)
    tokens: list[str] = []
    for word in _LATIN_WORD.findall(text):
        if word in EN_STOPWORDS or word in LIGHT_VERBS or word.isdigit():
            continue
        tokens.append(stem(word))
    for run in _CJK_RUN.findall(text):
        if run in ZH_STOPWORDS:
            continue
        if len(run) == 1:
            tokens.append(run)
        elif len(run) == 2:
            if run not in ZH_STOPWORDS:
                tokens.append(run)
        else:
            tokens.extend(run[i:i + 2] for i in range(len(run) - 1))
    return tokens


def char_ngrams(text: str, n: int = 3) -> list[str]:
    """Character n-grams over a space-stripped stream (language agnostic)."""
    stream = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", normalize(text))
    if len(stream) < n:
        return [stream] if stream else []
    return [stream[i:i + n] for i in range(len(stream) - n + 1)]


# --------------------------------------------------------------------------- #
# bilingual glossary (query expansion)
# --------------------------------------------------------------------------- #

# Chinese -> English terms used by the guide.  Expansion only ever *adds* terms
# to the query; it never rewrites it, so a wrong entry costs a little noise
# rather than an empty result.
GLOSSARY: dict[str, tuple[str, ...]] = {
    "海报": ("poster",),
    "汇报": ("presentation", "pitch"),
    "展示": ("presentation", "pitch", "demo"),
    "讲解": ("pitch", "presentation"),
    "提交": ("submission", "submit", "due"),
    "截止": ("due", "deadline"),
    "交付": ("deliver", "deliverable"),
    "期限": ("deadline", "due"),
    "报告": ("report",),
    "论文": ("paper", "report"),
    "正文": ("pages", "main text"),
    "页数": ("pages", "page"),
    "页": ("page", "pages"),
    "评分": ("grading", "points", "score"),
    "分数": ("points", "score", "grade"),
    "权重": ("weight", "points"),
    "占比": ("weight", "points", "percent"),
    "团队": ("team",),
    "小组": ("team", "group"),
    "分工": ("contribution", "responsibilities"),
    "贡献": ("contribution",),
    "声明": ("statement",),
    "生成式": ("generative", "ai"),
    "语料": ("corpus",),
    "语料库": ("corpus",),
    "版本": ("version",),
    "版本化": ("versioned",),
    "检索": ("retrieval",),
    "检索器": ("retriever",),
    "查询": ("query",),
    "拆解": ("decomposition", "planner"),
    "分解": ("decomposition",),
    "规划": ("planner", "planning"),
    "融合": ("fusion", "ensemble"),
    "集成": ("ensemble",),
    "引用": ("citation",),
    "引用修复": ("citation repair",),
    "草稿": ("draft",),
    "审阅": ("critic", "review"),
    "评测": ("evaluation", "measure"),
    "评估": ("evaluation", "measure"),
    "指标": ("metric", "measure"),
    "延迟": ("latency",),
    "耗时": ("latency", "runtime"),
    "消融": ("ablation",),
    "实验": ("experiment",),
    "基线": ("baseline",),
    "证据": ("evidence", "grounded"),
    "支撑": ("support", "grounded"),
    "标注": ("annotate", "label"),
    "回归": ("regression",),
    "测试集": ("test set", "suite"),
    "题目": ("question",),
    "问题": ("question",),
    "回答": ("answer",),
    "准确": ("accuracy", "correct"),
    "正确": ("correct",),
    "模型": ("model",),
    "调用": ("call", "api"),
    "预算": ("budget",),
    "数据": ("data",),
    "数据集": ("dataset",),
    "赛道": ("track",),
    "课程": ("course",),
    "讲座": ("lecture",),
    "演示": ("poster", "presentation", "demo"),
    "截止时间": ("deadline", "due"),
    "什么时候": ("when", "date"),
    "几点": ("time", "clock"),
    "多久": ("minutes", "duration"),
    "几分钟": ("minutes", "duration"),
    "多少人": ("size", "people"),
    "奖励": ("bonus", "points"),
    "加分": ("bonus", "points"),
    "扣分": ("penalty", "points"),
    "版权": ("license",),
    "许可证": ("license",),
    "隐私": ("personal data", "privacy"),
    "工具": ("tool", "toolbox"),
    "框架": ("framework",),
}

_GLOSSARY_MAX_PHRASE = max(len(k) for k in GLOSSARY)

# English -> English paraphrase expansion (query side only).
#
# The guide answers in its own register; questions ask in another.  "What must
# the report *contain*" meets "At most six pages ... motivation, related work";
# "where must the code be *published*" meets "Code *on GitHub*".  No amount of
# tuning closes that: the words simply do not overlap.
#
# This table is a deliberate, documented limitation, not a model.  It is small,
# hand-written, and biased towards the course vocabulary; on a held-out corpus
# the right answer is a semantic retriever, not a longer list.  Expansion only
# ever *adds* terms, so a wrong entry costs a little noise rather than an empty
# result.
EN_SYNONYMS: dict[str, tuple[str, ...]] = {
    "publish": ("public", "release", "github"),
    "contain": ("include", "list", "cover"),
    "due": ("deadline", "submission"),
    "deliver": ("deliverable", "deliverables"),
    "compare": ("baseline", "ablation"),
}


def _synonyms(tokens: list[str]) -> list[str]:
    out: list[str] = []
    for token in tokens:
        for term in EN_SYNONYMS.get(token, ()):
            out.extend(tokenize(term))
    return out


def expand_query_tokens(tokens: list[str], text: str) -> list[str]:
    """Append glossary translations for Chinese terms present in ``text``."""
    expanded = list(tokens)
    lowered = normalize(text)
    for zh, terms in GLOSSARY.items():
        if zh in lowered:
            for term in terms:
                expanded.extend(tokenize(term))
    expanded.extend(_synonyms(expanded))
    return expanded


def expand_text(text: str) -> str:
    """Same expansion, but as text (for the character-ngram retriever)."""
    lowered = normalize(text)
    extra = [term for zh, terms in GLOSSARY.items() if zh in lowered for term in terms]
    return lowered + (" " + " ".join(extra) if extra else "")


# --------------------------------------------------------------------------- #
# sentences
# --------------------------------------------------------------------------- #

_SENT = re.compile(r"(?<=[.!?;])\s+(?=[A-Z0-9(\"'])|(?<=[。！？；])")


def split_sentences(text: str) -> list[str]:
    return [s.strip() for s in _SENT.split(text) if s and s.strip()]


def truncate(text: str, limit: int = 240) -> str:
    text = text.strip()
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"
