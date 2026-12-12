"""Exercise command-line errors, transient failures and safe resume without a network."""

import io
import json
import tempfile
import unittest
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from rag import cli, generation
from rag.pipeline import get_config
from scripts import export_handoff, run_answer_experiments, run_experiments


def response():
    content = {"answer": "Insufficient evidence.", "citations": [], "abstained": True}
    return io.BytesIO(json.dumps({"choices": [{
        "message": {"content": json.dumps(content)}, "finish_reason": "stop",
    }]}).encode())


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.network = self.mock("rag.generation.urlopen")
        self.sleep = self.mock("rag.generation.time.sleep")
        self.mock("scripts.run_answer_experiments.load_api_key").return_value = "offline"
        stack = ExitStack()
        self.addCleanup(stack.close)
        stack.enter_context(redirect_stderr(io.StringIO()))
        stack.enter_context(redirect_stdout(io.StringIO()))

    def mock(self, name):
        patcher = patch(name)
        self.addCleanup(patcher.stop)
        return patcher.start()

    def batch(self, target, resume=None):
        args = ["--configs", "v0", "v1", "--question-id", "dev-03", "--out", str(target)]
        if resume:
            args.extend(["--resume-from", str(resume)])
        return run_answer_experiments.main(args)

    def test_reject_invalid_cli_options(self):
        cases = [
            (cli, ["--question", "q", "--config", "v1", "--planner", "llm"]),
            (cli, ["--question", "q", "--top-k", "0"]),
            (cli, ["--question", "q", "--per-query-k", "-1"]),
            (run_experiments, ["--repeat", "0"]),
            (run_experiments, ["--top-k", "-1"]),
            (export_handoff, ["--top-k", "0", "--question-id", "dev-03"]),
        ]
        for module, args in cases:
            with self.subTest(args=args), self.assertRaises(SystemExit) as error:
                module.main(args)
            self.assertEqual(error.exception.code, 2)
        for name in ("v0", "v2"):
            with self.assertRaises(ValueError):
                get_config(name, top_k=0)
        self.network.assert_not_called()

    def test_transient_retry(self):
        self.network.side_effect = [
            HTTPError("example", 429, "busy", {}, None), URLError(TimeoutError()), response(),
        ]
        _, metadata = generation.complete_json("test", {}, api_key="offline")
        self.assertEqual(metadata["request_attempts"], 3)
        self.assertEqual([call.args[0] for call in self.sleep.call_args_list], [1, 2])

    def test_stop_after_three_attempts(self):
        self.network.side_effect = TimeoutError()
        with self.assertRaises(generation.GenerationError):
            generation.complete_json("test", {}, api_key="offline")
        self.assertEqual(self.network.call_count, 3)

    def test_permanent_http_failure_and_resume(self):
        first, final = self.folder / "first.jsonl", self.folder / "final.jsonl"
        self.network.side_effect = [response(), HTTPError("example", 401, "denied", {}, None), response()]
        self.assertEqual(self.batch(first), 1)
        original = first.read_bytes()
        self.assertEqual(self.network.call_count, 2)
        self.assertEqual(self.batch(final, first), 0)
        self.assertEqual(self.network.call_count, 3)
        self.assertEqual(first.read_bytes(), original)
        records = [json.loads(line) for line in final.read_bytes().splitlines()]
        self.assertEqual(records[0], json.loads(original.splitlines()[0]))
        self.assertEqual([r["status"] for r in records], ["ok", "ok"])
        self.assertEqual(self.batch(self.folder / "again.jsonl", final), 0)
        self.assertEqual(self.network.call_count, 3)
        with self.assertRaises(SystemExit):
            self.batch(final, first)
        self.assertEqual(self.network.call_count, 3)

    def test_all_five_configs_through_batch_entry(self):
        from evaluation.formal import DEFAULT_GOLD, DEFAULT_CORPUS, load_jsonl, prepare, score_formal

        target = self.folder / "batch.jsonl"

        def fake_request(request, timeout):
            messages = json.loads(request.data)["messages"]
            payload = json.loads(messages[1]["content"])
            if "draft" in payload:
                content = {"issues": [], "revision": None}
            elif "prediction" in payload:
                content = {"citations": [], "unsupported_claims": []}
            else:
                return response()
            return io.BytesIO(json.dumps({"choices": [{
                "message": {"content": json.dumps(content)}, "finish_reason": "stop",
            }]}).encode())

        self.network.side_effect = fake_request
        args = ["--questions", "evaluation/holdout-v2.questions.json", "--out", str(target)]
        self.assertEqual(run_answer_experiments.main(args), 0)
        self.assertEqual(self.network.call_count, 320)
        rows = load_jsonl(target)
        self.assertEqual(len(rows), 200)
        report = score_formal(*prepare(DEFAULT_GOLD, DEFAULT_CORPUS), rows)
        for run in report["runs"].values():
            self.assertEqual(run["summary"]["successful_runs"], 40)
            self.assertEqual(run["summary"]["passed_count"], 10)

    def test_partial_last_line_and_mismatched_fingerprint(self):
        first = self.folder / "first.jsonl"
        self.network.side_effect = [response(), response(), response()]
        self.assertEqual(self.batch(first), 0)
        first.write_bytes(first.read_bytes().splitlines()[0] + b'\n{"bad')
        self.assertEqual(self.batch(self.folder / "fixed.jsonl", first), 0)
        row = json.loads(first.read_bytes().splitlines()[0])
        row["question_hash"] = "changed"
        first.write_text(json.dumps(row), encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.batch(self.folder / "invalid.jsonl", first)
        self.assertFalse((self.folder / "invalid.jsonl").exists())
        self.assertEqual(self.network.call_count, 3)
