"""Run with python3 -m unittest discover -s tests -v."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(os.environ.get("LINGWRITING_SKILL", ROOT / "skills" / "linguistics-writing"))
SCRIPT = SKILL / "scripts" / "lingcheck.py"
spec = importlib.util.spec_from_file_location("lingcheck", SCRIPT)
lc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lc)


class AuditTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def doc(self, content, name="draft.md"):
        path = self.root / name
        path.write_text(content, encoding="utf-8")
        return path

    @staticmethod
    def flags(report):
        return [(x["kind"], x["detail"]) for x in report["findings"]]

    def cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *args],
                              capture_output=True, encoding="utf-8", check=False)

    def test_subexamples_and_range(self):
        p = self.doc("See (1), (1a–b) and (1b).\n(1) a. Is Pat here?\n    b. Pat is here.\n")
        result = lc.audit(p)
        self.assertEqual(result["definitions"]["example"], {"1a": "L2", "1b": "L3"})
        self.assertFalse(result["findings"])

    def test_fullwidth_and_standalone_subletters(self):
        p = self.doc("例（2）中出现了什么？\n（2）\n a. 你来吗？\n    nǐ lái ma\n b. 你来吧。\n参见（2b）。")
        result = lc.audit(p)
        self.assertEqual(list(result["definitions"]["example"]), ["2", "2a", "2b"])
        self.assertFalse(result["findings"])

    def test_lost_and_duplicate_examples(self):
        p = self.doc("Examples (4a) and (4c) appear below.\n(4a) *X\n(4a) #X\n")
        flags = self.flags(lc.audit(p))
        self.assertIn(("duplicate-example", "4a also at L2"), flags)
        self.assertIn(("unresolved-example", "4c"), flags)

    def test_no_year_or_prose_as_example(self):
        p = self.doc("Jeong (2018) discusses two readings.\n(1) shows the contrast.\n(1) Are you sure?")
        result = lc.audit(p)
        self.assertEqual(result["definitions"]["example"], {"1": "L3"})
        self.assertFalse(result["findings"])

    def test_no_auto_correction_of_data(self):
        p = self.doc("(4) Unfortunately, May left.\nP occurred only in (4).\n遗憾的是，证据不全。[待核]\n")
        data = p.read_bytes()
        flags = self.flags(lc.audit(p))
        self.assertEqual(flags, [("editorial-query", "[待核]"), ("review-wording", "遗憾的是")])
        self.assertEqual(p.read_bytes(), data)

    def test_latex_refs_and_comments(self):
        p = self.doc(r"""\section{Data}
\ex \label{ex:a} A. % \label{ex:b}
\ex \label{ex:a} B.
\cref{ex:a,ex:b} and \ref{ex:a}. 50\% % \ref{ex:c}
""", "paper.tex")
        result = lc.audit(p, keeps=[r"50\%"])
        self.assertEqual(result["data_lines"], 2)
        self.assertEqual(self.flags(result), [("duplicate-label", "ex:a also at L2"),
                                              ("unresolved-label", "ex:b")])

    def test_judgment_and_unicode_loss(self):
        old = self.doc("(1) # TĀ lái 👩🏽‍💻\nH* H-H%\n", "original.txt")
        new = self.doc("(1) * TĀ lái 👩‍💻\nH* L-L%\n")
        result = lc.audit(new, old, keeps=["H* H-H%", "👩🏽‍💻"])
        self.assertEqual([k for k, _ in self.flags(result)],
                         ["data-line-before", "data-line-after", "literal-count", "literal-count"])

    def test_moved_paragraphs(self):
        old = self.doc("(1) ? Pat left.\n", "old.md")
        new = self.doc("Earlier prose.\n\n(1) ? Pat left.\n")
        self.assertFalse(lc.audit(new, old)["findings"])

    def test_reordered_examples(self):
        old = self.doc("(1) X\n(2) Y\n", "old.md")
        new = self.doc("(2) Y\n(1) X\n")
        self.assertEqual(self.flags(lc.audit(new, old))[0][0], "data-order")

    def test_terms_and_numeric_surface_forms(self):
        p = self.doc("Speaker commitment, speaker commitment. 40人 12.5% −0.83 .25 3,456 3SG")
        result = lc.audit(p, terms=["speaker commitment"], numbers=True)
        self.assertEqual(result["terms"]["speaker commitment"], {"count": 2, "at": ["L1"]})
        self.assertEqual(list(result["numbers"]), ["40", "12.5%", "−0.83", ".25", "3,456"])

    def test_numeric_diff_opt_in(self):
        old = self.doc("N = 78", "old.txt")
        new = self.doc("N = 79")
        self.assertFalse(lc.audit(new, old)["findings"])
        self.assertEqual(len(lc.audit(new, old, numbers=True)["findings"]), 2)

    def test_word_tables_runs_notes_and_revisions(self):
        p = self.root / "draft.docx"
        xml = '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("word/document.xml", xml + """
            <w:body><w:tbl><w:tr><w:tc><w:p>
            <w:r><w:t>（3）</w:t></w:r><w:r><w:t>答复🙂</w:t></w:r>
            <w:del><w:r><w:t>删除</w:t></w:r></w:del>
            </w:p></w:tc></w:tr></w:tbl></w:body></w:document>""")
            z.writestr("word/footnotes.xml", xml + """
            <w:footnote><w:p><w:r><w:t>见例（3）和（5）。</w:t></w:r></w:p></w:footnote></w:document>""")
        result = lc.audit(p, terms=["删除"], keeps=["（3）答复🙂"])
        self.assertEqual(result["keep"]["（3）答复🙂"]["count"], 1)
        self.assertEqual(result["terms"]["删除"]["count"], 0)
        self.assertEqual(self.flags(result), [("unresolved-example", "5")])
        self.assertEqual(result["findings"][0]["at"], "footnotes:p1")

    def test_cli_json_and_strict(self):
        p = self.doc("See (7).\n")
        self.assertEqual(self.cli(p).returncode, 0)
        run = self.cli(p, "--json", "--strict")
        self.assertEqual(run.returncode, 1)
        self.assertEqual(json.loads(run.stdout)["findings"][0]["detail"], "7")
        self.assertEqual(self.cli(self.doc("A."), "--strict").returncode, 0)

    def test_example_files(self):
        cases = ROOT / "examples"
        before = cases / "before.md"
        self.assertEqual(len(lc.audit(before)["findings"]), 2)
        self.assertFalse(lc.audit(cases / "after.md", before, keeps=["🙂"])["findings"])
        changed = lc.audit(cases / "changed.md", before, keeps=["🙂"])
        self.assertEqual([k for k, _ in self.flags(changed)], [
            "unresolved-example", "data-line-before", "data-line-after", "literal-count"])

    def test_bad_input(self):
        for filename in ("paper.docx", "paper.pdf"):
            run = self.cli(self.doc("invalid", filename))
            self.assertEqual(run.returncode, 2)
            self.assertNotIn("Traceback", run.stderr)
        self.assertEqual(self.cli(self.doc("A."), "--keep", "").returncode, 2)


if __name__ == "__main__":
    unittest.main()
