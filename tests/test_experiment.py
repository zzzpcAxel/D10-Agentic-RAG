"""Offline tests for the frozen run, provenance and paired stage analysis."""

import gzip
import json
import unittest
from copy import deepcopy

from evaluation.formal import (
    DEFAULT_CORPUS, DEFAULT_GOLD, load_jsonl, prepare, score_formal, validate_predictions,
)
from evaluation.paired import RESULTS, paired_scores
from rag.corpus import load_corpus
from rag.experiment import RETRIEVAL_CONFIGS, provenance
from rag.pipeline import Pipeline


class ExperimentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dataset, cls.gold, cls.corpus = prepare(DEFAULT_GOLD, DEFAULT_CORPUS)
        cls.rows = load_jsonl(RESULTS / "formal-v2-deepseek.jsonl.gz")
        cls.report = score_formal(cls.dataset, cls.gold, cls.corpus, cls.rows)
        cls.questions = {q["question_id"]: q["question"] for q in cls.gold}

    def test_exact_replay(self):
        with gzip.open(RESULTS / "formal-v2-scores.json.gz") as source:
            self.assertEqual(self.report, json.load(source))

    def test_every_retrieval(self):
        corpus = load_corpus()
        pipelines = {name: Pipeline(corpus, name) for name in set(RETRIEVAL_CONFIGS.values())}
        for row in self.rows:
            pipeline = pipelines[RETRIEVAL_CONFIGS[row["config"]]]
            result = pipeline.run(self.questions[row["question_id"]])
            self.assertEqual(result.passage_ids, row["retrieved_ids"])
            self.assertEqual(result.retrieval_calls, row["retrieval_calls"])

    def test_paired_outcomes(self):
        scores = paired_scores(self.gold, self.corpus, self.rows, self.report["runs"])
        for name in ("v3_review", "v4_review"):
            result = scores[name]
            self.assertEqual((result["before"], result["after"], result["revisions"]), (21, 20, 4 if name == "v3_review" else 5))
            self.assertEqual(result["lost"], ["holdout-13"])
            self.assertEqual(result["gained"], [])
        repair = scores["v4_repair"]
        self.assertEqual(repair["changed_lists"], 7)
        self.assertEqual(repair["citation_counts"], [[25, 51], [26, 53]])
        self.assertEqual(repair["lost"] + repair["gained"], ["holdout-20"])

    def test_official_run(self):
        self.assertEqual(len(self.rows), 200)
        self.assertEqual(sum(r["model_calls"] for r in self.rows), 320)
        self.assertTrue(all(r["api_provider"] == "deepseek" and r["model"] == "deepseek-flash"
                            for r in self.rows))

    def test_archive_requires_original_gold(self):
        altered = deepcopy(self.dataset)
        altered["questions"][0]["question"] += " changed"
        with self.assertRaises(ValueError):
            validate_predictions(altered, self.corpus, self.rows)

    def test_new_batch_and_integrity_checks(self):
        rows = deepcopy(self.rows)
        for row in rows:
            row.update(provenance(self.dataset["version"], self.questions[row["question_id"]],
                                  row["config"], row["api_provider"], row["requested_model"],
                                  row["model_settings"]))
        report = score_formal(self.dataset, self.gold, self.corpus, rows)
        self.assertEqual(report["runs"]["v2"]["summary"], self.report["runs"]["v2"]["summary"])
        original = next(r for r in rows if r["config"] == "v3")
        changes = {
            "question": "different", "question_hash": "wrong", "question_set_version": "other",
            "config": "v0", "config_hash": "wrong", "latency_ms": -1, "model_calls": 1,
            "retrieval_calls": 0, "retrieved_ids": ["P9999"], "answer": "unrecorded edit",
            "stages": [*original["stages"][:-1], {**original["stages"][-1], "model": "other"}],
        }
        for field, value in changes.items():
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_predictions(self.dataset, self.corpus, [{**original, field: value}])
        with self.assertRaises(ValueError):
            score_formal(self.dataset, self.gold, self.corpus, rows[:-1])
