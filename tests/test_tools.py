"""Offline tests (no network). Run: python3 -m unittest discover tests
Live tests against PubMed/ClinicalTrials.gov: LIVE=1 python3 -m unittest discover tests
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

import _common  # noqa: E402
import error_bank  # noqa: E402
import pubmed_digest  # noqa: E402
import verify_citations as vc  # noqa: E402

FAKE_SUMMARY = {
    "42727083": {
        "title": "Teaching Model Context Protocol, Retrieval-Augmented Generation, and AI Agents to a "
        "Multidisciplinary Hospital Workforce: Single-Group Pre-Post Survey Study.",
        "fulljournalname": "JMIR medical education",
        "source": "JMIR Med Educ",
        "pubdate": "2026 Aug 1",
        "authors": [{"name": "Baek G"}, {"name": "Lee H"}],
        "pubtype": ["Journal Article"],
    },
    "11111111": {
        "title": "Left atrial structure and function in diastolic dysfunction.",
        "fulljournalname": "J Am Coll Cardiol",
        "pubdate": "2019",
        "pubtype": ["Journal Article"],
    },
    "22222222": {
        "title": "Retracted: Miracle cure for everything.",
        "pubdate": "2015",
        "pubtype": ["Journal Article", "Retracted Publication"],
    },
    "99999999": {"error": "cannot get document summary"},
}


class Extract(unittest.TestCase):
    def test_finds_pmid_forms_and_dois(self):
        text = (
            "A (PMID: 123456)\nB pubmed.ncbi.nlm.nih.gov/2345678/\nC PMID 3456789.\n"
            "D doi:10.1056/NEJMoa2034577.\nE https://doi.org/10.2196/97822)"
        )
        got = [(k, i) for k, i, _ in vc.extract(text)]
        self.assertEqual(
            got,
            [("PMID", "123456"), ("PMID", "2345678"), ("PMID", "3456789"),
             ("DOI", "10.1056/NEJMoa2034577"), ("DOI", "10.2196/97822")],
        )

    def test_dedupes(self):
        self.assertEqual(len(vc.extract("PMID 1234567 and again PMID 1234567")), 1)


class Audit(unittest.TestCase):
    def run_audit(self, text):
        with mock.patch.object(vc, "esummary", side_effect=lambda ids: {i: FAKE_SUMMARY[i] for i in ids}):
            return {c.ident: c for c in vc.audit(text)}

    def test_statuses(self):
        r = self.run_audit(
            "Hospital staff learned MCP and AI agents (Baek, JMIR 2026, PMID 42727083)\n"
            "Statins prevent knee osteoarthritis flares in elderly women PMID 11111111\n"
            "Old paper PMID 22222222\n"
            "Made up PMID 99999999\n"
        )
        self.assertEqual(r["42727083"].status, "VERIFIED")
        self.assertEqual(r["11111111"].status, "MISMATCH")
        self.assertEqual(r["22222222"].status, "RETRACTED")
        self.assertEqual(r["99999999"].status, "NOT FOUND")

    def test_bare_id_is_not_mismatch(self):
        r = self.run_audit("See PMID 11111111")
        self.assertEqual(r["11111111"].status, "VERIFIED")

    def test_exit_codes(self):
        with mock.patch.object(vc, "esummary", side_effect=lambda ids: {i: FAKE_SUMMARY[i] for i in ids}), \
             tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write("PMID 42727083")
        try:
            with mock.patch.object(vc, "esummary", side_effect=lambda ids: {i: FAKE_SUMMARY[i] for i in ids}):
                self.assertEqual(vc.main([f.name]), 0)
            with open(f.name, "w") as g:
                g.write("no citations here")
            self.assertEqual(vc.main([f.name]), 2)
        finally:
            os.unlink(f.name)


class Overlap(unittest.TestCase):
    def test_overlap(self):
        self.assertGreater(_common.overlap("hospital AI agents MCP", "AI agents taught to hospital staff via MCP"), 0.9)
        self.assertEqual(_common.overlap("knee osteoarthritis statins", "left atrial function"), 0.0)


class Digest(unittest.TestCase):
    def test_query_builder(self):
        q = pubmed_digest.build_query("sepsis[tiab]", ["Meta-Analysis"])
        self.assertEqual(q, '(sepsis[tiab]) AND ("Meta-Analysis"[Publication Type])')
        self.assertEqual(pubmed_digest.build_query("x", []), "x")

    def test_digest_render(self):
        cfg = {"modules": [{"name": "Cardio", "query": "hf"}, {"name": "Empty", "query": "zzz"}]}
        with mock.patch.object(pubmed_digest, "esearch", side_effect=lambda q, **k: ["42727083"] if "hf" in q else []), \
             mock.patch.object(pubmed_digest, "esummary", return_value={"42727083": FAKE_SUMMARY["42727083"]}):
            md = pubmed_digest.digest(cfg, 7)
        self.assertIn("## Cardio  (1)", md)
        self.assertIn("PMID 42727083", md)
        self.assertIn("_Nothing new this period._", md)


class ErrorBank(unittest.TestCase):
    def test_add_quiz_stats(self):
        with tempfile.TemporaryDirectory() as d:
            bank = os.path.join(d, "e.csv")
            error_bank.main(["--bank", bank, "add", "--module", "Pharm", "--tool", "X", "--claim", "c",
                             "--correct", "k", "--source", "s", "--type", "outdated", "--harm", "high"])
            rows = error_bank.load(bank)
            self.assertEqual(len(rows), 1)
            self.assertIn("Spot the AI mistake", error_bank.quiz(rows, 5, None, 1))
            self.assertIn("1 high-harm", error_bank.stats(rows))

    def test_seed_bank_is_valid(self):
        path = os.path.join(os.path.dirname(__file__), "..", "error-bank", "errors.csv")
        rows = error_bank.load(path)
        self.assertGreaterEqual(len(rows), 5)
        for r in rows:
            self.assertIn(r["type"], error_bank.TYPES)
            self.assertIn(r["harm"], error_bank.HARMS)


@unittest.skipUnless(os.environ.get("LIVE"), "set LIVE=1 to hit PubMed")
class Live(unittest.TestCase):
    def test_real_pmid(self):
        r = {c.ident: c for c in vc.audit("PMID 42727083\nPMID 99999999")}
        self.assertEqual(r["42727083"].status, "VERIFIED")
        self.assertEqual(r["99999999"].status, "NOT FOUND")


if __name__ == "__main__":
    unittest.main()
