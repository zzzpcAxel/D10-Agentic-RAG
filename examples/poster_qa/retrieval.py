def retrieve(question: str, corpus: list[dict], *, top_k: int) -> list[dict]:
    """Rank the kickoff passages by keyword matches and return their evidence fields."""
    scored = [
        (sum(keyword in question for keyword in passage["keywords"]), passage)
        for passage in corpus
    ]
    ranked = sorted(scored, key=lambda item: item[0], reverse=True)
    evidence_fields = ("passage_id", "text", "source_url", "corpus_version")
    return [
        {field: passage[field] for field in evidence_fields}
        for score, passage in ranked[:top_k]
        if score > 0
    ]
