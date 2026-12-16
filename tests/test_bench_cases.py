"""Regression tests built from the public benchmark corpus (tidybytetools/benchmark, corpus/pdf).
Each case has a known right answer in fixtures/bench/truth.json."""
import json, os, re, sys, unittest
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
BX = os.path.join(HERE, "fixtures", "bench")
TRUTH = json.load(open(os.path.join(BX, "truth.json"), encoding="utf-8"))
TABLE_CASES = sorted(TRUTH["tables"]) + ["L2-merged-cells", "L3-borderless"]


def norm(c):
    return re.sub(r"\s+", " ", str(c or "")).strip()


def truth_tables(name):
    if name in TRUTH["tables"]:
        return TRUTH["tables"][name], set()
    t = TRUTH["layout"][name]
    return t["tables"], {tuple(x) for x in t["span_cells"]}


def grid_ok(truth, got, spans):
    """Share of truth cells found at the same row and column in the best matching table."""
    best = 0
    for g in got:
        ok = 0
        for i, r in enumerate(truth):
            for j, c in enumerate(r):
                v = norm(g[i][j]) if i < len(g) and j < len(g[i]) else None
                ok += v == norm(c) or ((i, j) in spans and v == "")
        best = max(best, ok)
    return best / sum(len(r) for r in truth)


def merge_pages(truth, got):
    hdr = [norm(c) for c in truth[0]]; rows = []
    for g in got:
        if g and len(g[0]) == len(truth[0]):
            for r in g:
                if [norm(c) for c in r] == hdr and rows:
                    continue
                rows.append(r)
    return [rows] if rows else []


def words(s):
    return re.findall(r"[a-z0-9]+", (s or "").lower())


def recall(texts, out):
    t = Counter(w for x in texts for w in words(x)); o = Counter(words(out))
    return sum((t & o).values()) / max(1, sum(t.values()))


def ocr_available():
    import shutil
    for mod in ("rapidocr", "rapidocr_onnxruntime"):
        try:
            __import__(mod)
            return True
        except Exception:
            pass
    return shutil.which("tesseract") is not None

import doc2md_lite as lite
import importlib.util
PYMUPDF = importlib.util.find_spec("pymupdf") is not None or importlib.util.find_spec("fitz") is not None


def md_tables(md):
    out, cur = [], []
    for line in md.splitlines() + [""]:
        t = line.strip()
        if t.startswith("|") and t.count("|") >= 2:
            cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", t.strip("|"))]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c) and any(cells):
                continue
            cur.append(cells)
        elif cur:
            out.append(cur); cur = []
    return out


class BenchCases(unittest.TestCase):
    def conv(self, name, **kw):
        return lite.convert(os.path.join(BX, name + ".pdf"), **kw)

    def test_borderless_and_ruled_tables_auto(self):
        # default table mode finds ruled AND borderless tables (no PyMuPDF needed)
        for name in TABLE_CASES:
            with self.subTest(name=name):
                md, _ = self.conv(name, table_fallback=False)
                truth, spans = truth_tables(name)
                got = md_tables(md)
                for t in truth:
                    g = merge_pages(t, got) if name.startswith("05") else got
                    self.assertEqual(grid_ok(t, g, spans), 1.0, f"{name}: {got}")

    def test_lines_mode_keeps_old_behaviour(self):
        md, info = self.conv("08-borderless-between-text", tables="lines")
        self.assertEqual(info["tables"], 0)

    def test_two_column_reading_order(self):
        md, info = self.conv("L1-two-column")
        lay = TRUTH["layout"]["L1-two-column"]
        pos = [words(md).index(m.lower()) for m in lay["order"]]
        self.assertEqual(pos, sorted(pos), md[:600])
        self.assertGreaterEqual(recall(lay["body"], md), 0.99)
        self.assertTrue(md.startswith("# Field notes on quiet harbors"))

    def test_headers_footers_watermark_removed(self):
        md, info = self.conv("L4-headers-footers")
        lay = TRUTH["layout"]["L4-headers-footers"]
        low = md.lower()
        for b in ("northwind logistics", "internal memo", "draft"):
            self.assertNotIn(b, low)
        self.assertIsNone(re.search(r"\bpage\s*\d+\b", low))
        self.assertGreaterEqual(recall(lay["body"], md), 0.99)
        self.assertGreater(info["removed"]["header_footer"], 0)
        self.assertGreater(info["removed"]["watermark"], 0)

    def test_keep_headers_switch(self):
        md, _ = self.conv("L4-headers-footers", keep_headers=True)
        self.assertIn("NORTHWIND LOGISTICS", md)

    def test_triage_flags_scanned_page_cheaply(self):
        tri = lite.triage(os.path.join(BX, "L5-scanned.pdf"))
        self.assertEqual(tri[0]["flag"], "scanned")
        self.assertGreater(tri[0]["image_ratio"], 0.9)
        tri = lite.triage(os.path.join(BX, "L1-two-column.pdf"))
        self.assertEqual(tri[0]["flag"], "")

    def test_scanned_page_without_ocr_is_reported(self):
        md, info = self.conv("L5-scanned", ocr="off")
        self.assertEqual(info["scanned_pages"], [1])
        self.assertEqual(info["ocr_pages"], [])

    @unittest.skipUnless(ocr_available(), "no OCR engine installed (pip install doc2md-lite[ocr] or install tesseract)")
    def test_scanned_page_ocr(self):
        md, info = self.conv("L5-scanned")
        self.assertEqual(info["ocr_pages"], [1])
        self.assertGreaterEqual(recall(TRUTH["layout"]["L5-scanned"]["body"], md), 0.9)

    def test_text_pages_never_touch_ocr(self):
        _, info = self.conv("L1-two-column")
        self.assertEqual(info["ocr_pages"], [])

    @unittest.skipUnless(PYMUPDF, "PyMuPDF not installed")
    def test_pymupdf_fallback_does_not_break(self):
        md, _ = self.conv("L3-borderless", table_fallback=True)
        truth, spans = truth_tables("L3-borderless")
        self.assertEqual(grid_ok(truth[0], md_tables(md), spans), 1.0)


if __name__ == "__main__":
    unittest.main()
