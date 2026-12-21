"""Verify archived D10 results offline. No network, model weights or output files."""

import gzip
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from evaluation import formal
from rag.graph_api import digest, read
from scripts import score_graph_dev, score_graph_holdout

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "eval"


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"Mismatch in {label}")


def verify_graph():
    graph = EVAL / "graph-stage2"
    hashes = read(graph / "sha256.json")
    for name, expected in hashes.items():
        check(hashlib.sha256((graph / name).read_bytes()).hexdigest(), expected, name)
    archives = [EVAL / "graph-sample-20.zip"]
    archives.extend(EVAL / f"graph-stage{i}/cache.zip" for i in (2, 3, 4))
    for archive in archives:
        with ZipFile(archive) as z:
            check(z.testzip(), None, archive.name)
    for stage in (3, 4):
        folder = EVAL / f"graph-stage{stage}"
        manifest = read(folder / "manifest.json")
        check(manifest["index"], digest(hashes), folder.name)
        if stage == 4:
            for name, expected in manifest["code"].items():
                check(digest((ROOT / name).read_text(encoding="utf8")), expected, name)
            continue
        reviews = read(folder / "audit.json")
        files = {p.name for p in (folder / "runs").glob("*.json")}
        for row in reviews:
            name = f"{row['id']}-{row['method']}.json"
            if name not in files:
                raise ValueError(f"Missing or duplicate review for {name}")
            files.remove(name)
            path = folder / "runs" / name
            # Dev review hashes the original bytes. Holdout hashes canonical JSON.
            anchor = hashlib.sha256(path.read_bytes()).hexdigest() if stage == 3 else digest(read(path))
            check(anchor, row["anchor"], name)
        check(files, set(), f"{folder.name} review coverage")
        print(f"{folder.name}: {len(reviews)} archived answers matched their reviews")


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so development scoring checks stay enabled.")
    data = EVAL / "c-results"
    inputs = formal.prepare(formal.DEFAULT_GOLD, formal.DEFAULT_CORPUS)
    predictions = formal.load_jsonl(data / "formal-v2-deepseek.jsonl.gz")
    original = formal.score_formal(*inputs, predictions)
    expected = json.loads(gzip.decompress((data / "formal-v2-scores.json.gz").read_bytes()))
    check(original, expected, "V0-V4 scores")
    print("Main /40", {k: v["summary"]["passed_count"] for k, v in original["runs"].items()})

    from evaluation.paired import paired_scores
    check(paired_scores(inputs[1], inputs[2], predictions, original["runs"]),
          read(data / "comparisons.json")["stages"], "paired edits")
    check({row["api_provider"] for row in predictions}, {"deepseek"}, "official provider")
    manifest = read(EVAL / "graph-stage4/manifest.json")
    check(original["model"], manifest["model"], "same API model")
    check(original["model_settings"], manifest["settings"], "same API settings")
    verify_graph()
    dev, holdout = EVAL / "graph-stage3", EVAL / "graph-stage4"
    check(score_graph_dev.score(dev), read(dev / "scores.json"), "development scores")
    supplement = score_graph_holdout.score(holdout)
    check(supplement, read(holdout / "scores.json"), "holdout scores")
    print("Supplement /40", {k: v["summary"]["passed_count"] for k, v in supplement["runs"].items()})
    for row in predictions:
        if row["config"] == "v2":
            name = row["question_id"] + "-v2.json"
            check(read(holdout / "runs" / name)["source_order"], row["retrieved_ids"], name)
    print("OK: archived scores, graph files, review links and V2 rankings verified.")


if __name__ == "__main__":
    main()
