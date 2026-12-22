# Benchmarks for doc2md-lite

These numbers come from our benchmark run of 2026-12-21 17:01 UTC. Every number is taken from results/results.json. Charts and the full comparison: https://tidybytetools.com/benchmarks/

- PDF tables: doc2md-lite puts 100.0% of table cells in the right place. Docling gets 83.3%, and PyMuPDF find_tables gets 100.0% (a tie with the best).
- It starts in 0.078 s, vs 7.989 s for Docling. It leaves 0 of 12 running header, footer and watermark pieces in the text; Docling leaves 3.
- Scanned pages: with an OCR engine installed it finds 1.0 of the words on our scanned page. In a plain install with no OCR it finds 0.0.
- Web pages: doc2md-lite cuts 85.4% of the tokens vs the raw HTML. Docling cuts 82.3%, MarkItDown 78.3%.

![pdf-cold-start](benchmarks/pdf-cold-start.png)

## Where we lose

- Nothing in this run.

Honest note: on the PDF set doc2md-lite uses 617.3 MB of memory at peak, because it loads OCR for the scanned page. pdfplumber uses 62.7 MB.

## How it was tested

- Every test file is made by a script, so the right answer is known. Each tool runs with its default settings.
- Cold start is the median of 3 fresh runs. Peak memory is the most memory the process used.
- The plain-AI (LLM) baseline was not run (no LLM API key in the environment).
- Setup: Python 3.12, pinned packages, rerun every Monday by GitHub Actions.
