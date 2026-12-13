"""Integration checks against the actual compiled executable and committed review."""
import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAW = ROOT / ".lake/build/bin/law"


def at(label, path="", trigger="affirmed", exception="denied", index=0):
    return dict(label=label, path=path, index=index, trigger=trigger, exception=exception)


def compare(high=(), civil=(), criminal=()):
    question = dict(constitution=high, civil=civil, criminal=criminal)
    return json.loads(subprocess.check_output([LAW, "compare", "-"], input=json.dumps(question), text=True))


class JointChecks(unittest.TestCase):
    high = [at("CF:183", "p3")]
    civil = [at("102")]

    def test_same_issue(self):
        self.assertEqual(compare(self.high, self.civil)["resolution"],
                         {"status": "compatible", "controlling": ["prohibition", "prohibition"]})

    def test_no_implicit_approval(self):
        cases = [
            ([], self.civil, [], "noConstitutionalRule"),
            (self.high, [], [], "noCodeRule"),
            ([at("CF:183", "p3", trigger=None)], self.civil, [], "unresolvedConstitution"),
            (self.high, [at("102", exception="affirmed")], [], "noCodeRule"),
            (self.high, [at("102", trigger="pending")], [], "unresolvedCode"),
            (self.high, self.civil, [at("CP:1", index=100)], "unresolvedCode"),
        ]
        for high, civil, criminal, status in cases:
            with self.subTest(status=status):
                self.assertEqual(compare(high, civil, criminal)["resolution"]["status"], status)

    def test_synthetic_conflict(self):
        # Artificially group unrelated entries to exercise force resolution only.
        # This pairing makes no assertion about their actual legal scope.
        duty = [at("413")]
        self.assertEqual(compare(self.high, duty)["resolution"],
                         {"status": "displaced", "controlling": ["prohibition"]})
        self.assertEqual(compare(self.high, duty, [at("CP:1")])["resolution"],
                         {"status": "unresolvedCode", "controlling": ["prohibition"]})

    def test_every_review_entry_blocks(self):
        rows = (ROOT / "constitution/results/cross/faults.jsonl").read_text().splitlines()
        flags = [json.loads(row) for row in rows]
        self.assertEqual(len(flags), 24)
        for f in flags:
            with self.subTest(finding=f["id"]):
                domain = "civil" if f["code"] == "cc" else "criminal"
                choice = at(f["label"].removeprefix("CC:"), f["path"])
                result = compare(self.high, **{domain: [choice]})
                self.assertIn(f["id"], [hit["id"] for hit in result["findings"]])
                self.assertEqual(result["resolution"]["status"], "review")

    def test_unknown_field(self):
        data = '{"constitution":[],"civil":[],"criminal":[],"approve":true}'
        run = subprocess.run([LAW, "compare", "-"], input=data, text=True, capture_output=True)
        self.assertNotEqual(run.returncode, 0)
