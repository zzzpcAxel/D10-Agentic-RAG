import re


def contains_fact(text: str, fragment: str) -> bool:
    normalized_fragment = "".join(fragment.split())
    pattern = rf"(?<!\d){re.escape(normalized_fragment)}(?!\d)"
    return bool(re.search(pattern, "".join(text.split())))


def evaluate(prediction: dict, gold: dict) -> dict:
    """Check expected facts and their source passages for the kickoff question."""
    if prediction["question_id"] != gold["question_id"]:
        raise ValueError("The prediction and gold question IDs must match.")

    if not gold["answerable"]:
        passed = prediction["abstained"] and not prediction["citations"]
        reason = "正确拒答" if passed else "对语料内不可答的问题给出了答案"
        return {"passed": passed, "checks": [{"point": "拒答", "passed": passed, "reason": reason}]}

    evidence = {passage["passage_id"]: passage["text"] for passage in prediction["retrieved_passages"]}
    checks = []
    for expected in gold["expected_points"]:
        fragment = expected["answer_fragment"]
        matched_citations = [
            citation for citation in prediction["citations"]
            if contains_fact(citation["claim"], fragment)
        ]
        if not contains_fact(prediction["answer"], fragment):
            passed, reason = False, "缺少答案要点"
        elif not matched_citations:
            passed, reason = False, "答案要点缺少引用"
        else:
            passed = all(
                citation["passage_id"] in expected["passage_ids"]
                and contains_fact(evidence.get(citation["passage_id"], ""), fragment)
                for citation in matched_citations
            )
            reason = "答案和引用正确" if passed else "答案正确，引用错段"
        checks.append({"point": expected["label"], "passed": passed, "reason": reason})
    return {"passed": bool(checks) and all(check["passed"] for check in checks), "checks": checks}
