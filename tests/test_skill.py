"""Verify agent behavior against the checked-in statutes and the real Lean binary."""
import copy
from collections import defaultdict
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/brazilian-law"
sys.path.insert(0, str(SKILL / "scripts"))
from corpus import Corpus, key
from dossier import assess, render
from law import Lean


def example(name):
    return json.loads((ROOT / "examples" / f"{name}.json").read_bytes())


def run(*args, data=None, expect=0):
    p = subprocess.run([ROOT / "law", *args], input=data, text=True, capture_output=True, cwd=ROOT)
    if p.returncode != expect:
        raise AssertionError((p.returncode, p.stderr, p.stdout[:150]))
    return p.stdout


class AgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = Corpus(ROOT)
        cls.lean = Lean(ROOT)

    def setUp(self):
        self.data = example("urban")
        self.issue = self.data["issues"][0]
        self.source = self.issue["citations"][1]
        self.test = self.issue["tests"][0]

    def check(self, open_items=True):
        result = assess(self.data, self.c, self.lean)
        self.assertEqual(bool(result["open_items"]), open_items)
        self.assertTrue(result["human_review_required"])
        for name in ("law_currentness_verified", "prose_verified", "facts_verified"):
            self.assertFalse(result[name])
        return result

    def test_source_integrity(self):
        self.assertEqual(self.c.summary["units"], 11102)
        self.assertEqual(self.c.summary["cross_findings"], 24)
        self.assertEqual(self.c.summary["annotations"], 10785)
        for index in (self.c.rules, self.c.findings, self.c.refs):
            self.assertFalse(set(index) - self.c.units.keys())
        with tempfile.TemporaryDirectory() as scratch:
            folder = Path(scratch)
            (folder / "tools").mkdir()
            shutil.copy(ROOT / "tools/agent-data.sha256", folder / "tools")
            (folder / "constitution/data").mkdir(parents=True)
            (folder / "constitution/data/corpus.json").write_text("{}")
            with self.assertRaisesRegex(ValueError, "Unverified data file"):
                Corpus(folder)

    def test_every_lean_unit_annotation_and_catalog_index(self):
        raw = subprocess.check_output(["lake", "env", "lean", "--run", "tests/Correspondence.lean"],
                                      cwd=ROOT, text=True)
        rows = defaultdict(list)
        for kind, label, path, *values in map(json.loads, raw.rstrip("\n").split("\n")):
            rows[kind, key(label, path)].append(values)
        # Across units the batches may have a different order. Within a unit
        # order determines the index used by an agent in its applications.
        for ref, u in self.c.units.items():
            self.assertEqual(rows.pop(("unit", ref), []),
                             [[u["words"], u["printed"], u["status"], u["notes"], u["rubric"] or ""]], ref)
            annotations, entries = [], []
            for rule in self.c.rules.get(ref, []):
                values = [rule[k] for k in ("kind", "who", "what", "cond", "exc", "when", "amt", "scope", "quote")]
                annotations.append(values + [[[loc["art"], loc["path"]] for loc in rule["refs"]]])
                if rule["kind"] in {"permission", "duty", "prohibition"}:
                    entries.append([rule["kind"], rule["quote"]])
            self.assertEqual(rows.pop(("norm", ref), []), annotations, ref)
            self.assertEqual(rows.pop(("entry", ref), []), entries, ref)
        self.assertFalse(rows, list(rows)[:5])

    def test_search_and_paths(self):
        hit = self.c.search("imoveis usucapiao", "constitution", 5, False)
        self.assertIn("CF:183#p3", [h["ref"] for h in hit["results"]])
        self.assertTrue(self.c.show("CPP:28-A#p2/I")["source"]["excerpt"])
        self.assertIn("CC:1.240", self.c.units)
        self.assertNotIn("CC:1240", self.c.units)
        self.assertFalse(any(r.startswith("PL") for r in self.c.units))
        self.assertEqual(self.c.show("CC:3#I")["status"], "revoked")
        self.assertIn("CF:183#p3", [u["ref"] for u in json.loads(run("show", "--article", "CF:183"))])

    def test_all_findings_and_nested_paths(self):
        for f in map(json.loads, (ROOT / "constitution/results/cross/faults.jsonl").read_text().splitlines()):
            ref = f["label"] + ("#" + f["path"] if f["path"] else "")
            self.assertIn(f, self.c.show(ref)["findings"])
        self.assertTrue(any(h.get("code") == "cc" for h in self.c.warnings("CC:1.790#I")))
        self.assertTrue(any(h.get("code") == "penal" for h in self.c.warnings("CP:112#I/a")))
        self.assertFalse(any(h.get("code") == "penal" for h in self.c.warnings("CP:112#II")))

    def test_working_draft(self):
        issue = self.check(False)["issues"][0]
        self.assertEqual(issue["lean"]["resolution"]["status"], "compatible")
        self.assertEqual(issue["tests"][0]["actual"], {"blocked": {"reason": "publicProperty"}})
        draft = run("draft", "examples/urban.json")
        for text in ("MINUTA PARA REVISÃO", "natureza pública", "planalto.gov.br", "Objeção", "F1"):
            self.assertIn(text, draft)

    def test_age_screen_does_not_invent_catalog_entry(self):
        result = json.loads(run("review", "examples/age.json", expect=2))
        issue = result["issues"][0]
        self.assertTrue(issue["tests"][0]["matches_expected"])
        self.assertEqual(issue["lean"]["resolution"]["status"], "noConstitutionalRule")
        self.assertTrue(result["open_items"])

    def test_unsupported_quote_excluded(self):
        self.source["quote"] = "Texto inventado"
        result = self.check()
        self.assertNotIn("Texto inventado", render(self.data, result))
        self.assertFalse(result["issues"][0]["sources"][1]["quote_matches"])
        self.assertTrue(result["issues"][0]["tests"][0]["skipped"])

    def test_missing_and_inactive(self):
        for ref in ("CC:3#I", "CC:999999", "CC:1.358-J#p5", "CPP:28-A#p2/I", "CC:1.790"):
            with self.subTest(ref=ref):
                self.source.update(ref=ref, quote=self.c.units.get(ref, {}).get("words") or "indisponível")
                self.check()

    def test_missing_fact_or_unresolved_interpretation(self):
        for status in ("unknown", "disputed", "assumed"):
            self.data["facts"][0]["status"] = status
            self.check()
        self.data["facts"][0]["status"] = "documented"
        app = self.source["applications"][0]
        for trigger in ("pending", None, "denied"):
            app["trigger"] = trigger
            self.check()
        app.update(index=888, trigger="affirmed")
        self.check()

    def test_incorrect_expectation_and_irrelevant_authority(self):
        self.test["expected"] = {"ok": {"value": True}}
        self.assertFalse(self.check()["issues"][0]["tests"][0]["matches_expected"])
        self.test.update(refs=["CC:102"], query={"prescription": {"claim": "rent", "creditedYears": 2}})
        self.assertTrue(self.check()["issues"][0]["tests"][0]["skipped"])

    def test_unresolved_case_even_if_expected(self):
        self.test["query"]["possession"]["facts"]["publicProperty"] = None
        self.test["expected"] = self.lean("civil", self.test["query"])
        self.assertIn("missing", self.test["expected"])
        self.check()

    def test_invalid_structure_and_duplicate_keys(self):
        for bad in ('{"military":1,"military":2}', '{"military":10,"extra":true}', 'null', '{"military":1.5}'):
            self.assertEqual(run("run", "constitution", data=bad, expect=1), "")
        self.issue["citations"].append(copy.deepcopy(self.source))
        with self.assertRaises(ValueError):
            self.check()

    def test_cli_round_trips(self):
        self.assertEqual(json.loads(run("run", "compare", "examples/compare.json"))["resolution"]["status"],
                         "compatible")
        self.assertEqual(json.loads(run("catalog", "CC:102"))["entries"][0]["force"], "prohibition")
        self.assertEqual(json.loads(run("catalog", "CF:228"))["entries"], [])
        self.assertEqual(len(json.loads(run("samples", "criminal"))), 10)

    def test_detached_install(self):
        with tempfile.TemporaryDirectory() as scratch:
            dst = Path(scratch) / "brazilian-law"
            shutil.copytree(SKILL, dst)
            env = dict(os.environ, BRAZILIAN_LAW_ROOT=str(ROOT))
            output = subprocess.check_output([sys.executable, "-I", dst / "scripts/law.py", "verify"],
                                             cwd=scratch, env=env)
            self.assertEqual(json.loads(output), self.c.summary)
