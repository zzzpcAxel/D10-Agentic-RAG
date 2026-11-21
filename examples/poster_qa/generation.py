def generate(passages: list[dict]) -> dict:
    """Build an offline extractive answer from the evidence delivered by retrieval."""
    citations = [
        {"claim": passage["text"], "passage_id": passage["passage_id"]}
        for passage in passages
    ]
    return {
        "answer": "".join(citation["claim"] for citation in citations) or "目前没有找到可以回答的证据。",
        "citations": citations,
        "abstained": not citations,
    }
