import json, os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, ROOT)
import doc2md_lite as lite
FX = os.path.join(HERE, "fixtures")
CLI = os.path.join(ROOT, "doc2md_lite.py")


class T(unittest.TestCase):
    def cli(self, *args):
        return subprocess.run([sys.executable, CLI, *args], capture_output=True, text=True)

    def html_md(self, html):
        return lite.blocks_to_md(lite.html_blocks(html, is_text=True))

    def test_pdf(self):
        md, info = lite.convert(os.path.join(FX, "store-report.pdf"))
        self.assertTrue(md.startswith("# Spring Store Report"))
        self.assertIn("| West | 15 | $61,300 |", md)
        self.assertEqual(md.count("$61,300"), 1)
        self.assertIn("- Check again in June.", md)
        self.assertEqual(info["tables"], 1)

    def test_html(self):
        md, _ = lite.convert(os.path.join(FX, "returns-help.html"))
        self.assertIn("# How returns work", md)
        self.assertIn("| Gift card | 1 day |", md)
        self.assertNotIn("console.log", md)
        self.assertNotIn("Copyright", md)

    def test_html_table_colspan(self):
        md = self.html_md("<table><tr><th>A</th><th>B</th></tr><tr><td colspan='2'>wide</td></tr></table>")
        self.assertIn("| A | B |\n| --- | --- |\n| wide |  |", md)

    def test_html_table_rowspan(self):
        md = self.html_md("<table><tr><th>A</th><th>B</th></tr><tr><td rowspan='2'>tall</td><td>a</td></tr><tr><td>b</td></tr></table>")
        self.assertIn("| A | B |\n| --- | --- |\n| tall | a |\n|  | b |", md)

    def test_html_table_spans_together(self):
        md = self.html_md("<table><tr><td rowspan='2' colspan='2'>big</td><td>a</td></tr><tr><td>b</td></tr></table>")
        self.assertIn("| big |  | a |\n| --- | --- | --- |\n|  |  | b |", md)

    def test_html_table_reported_case(self):
        html = "<table><tr><th rowspan='2'>Region</th><th colspan='2'>Sales</th></tr><tr><th>2025</th><th>2026</th></tr><tr><td>North</td><td>1</td><td>2</td></tr></table>"
        md = self.html_md(html)
        self.assertIn("| Region | Sales |  |\n| --- | --- | --- |\n|  | 2025 | 2026 |\n| North | 1 | 2 |", md)

    def test_html_table_bad_spans(self):
        md = self.html_md("<table><tr><td colspan='0'>a</td><td colspan='abc'>b</td><td rowspan='abc'>c</td></tr></table>")
        self.assertIn("| a | b | c |", md)
        md = self.html_md("<table><tr><td colspan='100000'>x</td></tr></table>")
        cells = [c.strip() for c in md.splitlines()[0].strip("|").split("|")]
        self.assertEqual(len(cells), 100)

    def test_html_table_without_spans(self):
        html = "<table><tr><th>Paid with</th><th>Refund time</th></tr><tr><td>Card</td><td>3-5 days</td></tr><tr><td>Gift card</td><td>1 day</td></tr></table>"
        md = self.html_md(html)
        self.assertIn("| Paid with | Refund time |\n| --- | --- |\n| Card | 3-5 days |\n| Gift card | 1 day |", md)

    def test_html_table_nested_spans(self):
        html = "<table><tr><td>outer</td><td><table><tr><td colspan='5'>inner</td></tr></table></td></tr><tr><td colspan='2'>wide</td></tr></table>"
        md = self.html_md(html)
        self.assertIn("| outer | inner |\n| --- | --- |\n| wide |  |", md)

    def test_docx_refused(self):
        with self.assertRaises(ValueError):
            lite.convert("x.docx")

    def test_cli_writes_file_and_json(self):
        out = os.path.join(tempfile.mkdtemp(), "r.md")
        r = self.cli(os.path.join(FX, "store-report.pdf"), "-o", out, "--json")
        self.assertEqual(r.returncode, 0)
        s = json.loads(r.stdout)
        self.assertTrue(s["ok"]); self.assertEqual(s["tables"], 1)
        self.assertIn("## Sales by region", open(out, encoding="utf-8").read())

    def test_cli_stdout_and_no_tip_when_piped(self):
        r = self.cli(os.path.join(FX, "returns-help.html"), "-o", "-")
        self.assertTrue(r.stdout.startswith("# How returns work"))
        self.assertNotIn("gumroad", r.stdout)

    def test_cli_error(self):
        r = self.cli("missing.pdf", "--json")
        self.assertEqual(r.returncode, 1)
        self.assertFalse(json.loads(r.stdout)["ok"])


if __name__ == "__main__":
    unittest.main()
