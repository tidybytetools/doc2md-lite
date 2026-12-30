<p>
  <a href="https://github.com/tidybytetools">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/tidybytetools/doc2md-lite/main/assets/tidybytetools-lockup-dark.png">
      <img alt="Tidy Byte Tools" src="https://raw.githubusercontent.com/tidybytetools/doc2md-lite/main/assets/tidybytetools-lockup-light.png" height="44">
    </picture>
  </a>
</p>

# doc2md-lite: PDF to Markdown and HTML to Markdown converter

<!-- tbt-top-cta -->
[![Run it hosted, no install](https://img.shields.io/badge/Run%20it%20hosted-no%20install-0b7285?style=for-the-badge)](https://apify.com/tidybytetools/doc-to-markdown?ref=readme_top_button)

**One-line install:** `pipx install doc2md-lite` (or `pip install doc2md-lite`). Hosted runs are pay per use on Apify. Apify's free plan includes monthly credit, enough to try it.

**Install in Claude Code:** `claude mcp add doc2md-lite -- uvx --from "doc2md-lite[mcp]" doc2md-lite-mcp`  
**Use it when you ask:** "Turn this PDF or saved web page into Markdown."

[![Tests](https://github.com/tidybytetools/doc2md-lite/actions/workflows/tests.yml/badge.svg)](https://github.com/tidybytetools/doc2md-lite/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/tidybytetools/doc2md-lite/blob/main/LICENSE)
[![Version](https://img.shields.io/github/v/release/tidybytetools/doc2md-lite?label=version)](https://github.com/tidybytetools/doc2md-lite/releases)
[![Apify](https://apify.com/actor-badge?actor=tidybytetools/doc-to-markdown)](https://apify.com/tidybytetools/doc-to-markdown?ref=readme)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/tidybytetools/doc2md-lite)
[![PyPI](https://img.shields.io/pypi/v/doc2md-lite)](https://pypi.org/project/doc2md-lite/)
[![Downloads](https://img.shields.io/pypi/dm/doc2md-lite)](https://pypi.org/project/doc2md-lite/)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/tidybytetools/doc2md-lite/badge)](https://scorecard.dev/viewer/?uri=github.com/tidybytetools/doc2md-lite)
[![Glama](https://glama.ai/mcp/servers/tidybytetools/doc2md-lite/badges/score.svg)](https://glama.ai/mcp/servers/tidybytetools/doc2md-lite)

🌐 [English](https://github.com/tidybytetools/doc2md-lite/blob/main/README.md) · [日本語](https://github.com/tidybytetools/doc2md-lite/blob/main/README.ja.md) · [简体中文](https://github.com/tidybytetools/doc2md-lite/blob/main/README.zh-CN.md) · [Español](https://github.com/tidybytetools/doc2md-lite/blob/main/README.es.md) · [Português (Brasil)](https://github.com/tidybytetools/doc2md-lite/blob/main/README.pt-BR.md)

**Free. No API key. Runs on your own computer, so your files stay with you.**

A tool that turns a text PDF or a saved web page (.html) into clean Markdown. Tables stay real Markdown tables.

Need it in the cloud with no install? The pay-per-use version is on [Apify](https://apify.com/tidybytetools/doc-to-markdown?ref=readme).

## Is this the right tool?

**Use it when** you have a text PDF or a saved HTML file and want clean Markdown with tables kept as Markdown tables, from a small MIT install.

**Skip it when:**
- You need many more file types (Office files, images, audio). [MarkItDown](https://github.com/microsoft/markitdown) reads more formats.
- Your PDFs are scans or have hard layouts. Use an OCR or layout tool such as [Docling](https://github.com/docling-project/docling) (bigger install).
- You need Word files or RAG chunks from this tool. Those are in the paid version.

**Alternative to:** MarkItDown and pymupdf4llm for the text-PDF and HTML case. pymupdf4llm uses the AGPL license; this one is MIT.

## Quickstart (about 10 seconds)

```bash
pip install doc2md-lite
doc2md-lite report.pdf        # writes report.md
doc2md-lite page.html -o -    # print the Markdown on screen
```

The output of a real run is in the example below.

## Example

From a saved help page (`returns-help.html` in the tests folder), an actual run wrote this Markdown:

````markdown
# How returns work

You can send back most items within **30 days**. See the [full policy](https://example.com/policy).

## Steps

1. Open your order.
2. Pick *Return item*.
    - Print the label.
3. Drop it off.

## Refund times

| Paid with | Refund time |
| --- | --- |
| Card | 3-5 days |
| Gift card | 1 day |

### Code for developers

```bash
curl https://example.com/api/returns
```
````

Scanned pages are skipped. This free tool does not read Word files and does not download web pages — save the page first.

![A terminal run of doc2md-lite turning a saved help page into Markdown](https://raw.githubusercontent.com/tidybytetools/doc2md-lite/main/docs/demo.gif)

Need Word files, chunks for AI search (RAG), whole folders or page ranges? The paid version does that: **[doc2md on Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=doc2md-lite)**

Runs on your own computer, so your files are never uploaded anywhere. MIT license. Python 3.10 or newer, on Windows, Mac and Linux.

Also searched as: ES: convertir PDF a Markdown / PT: converter PDF para Markdown / DE: PDF in Markdown umwandeln / FR: convertir un PDF en Markdown / JA: PDFをMarkdownに変換

## Benchmark

- PDF tables: doc2md-lite puts 100.0% of table cells in the right place. Docling gets 83.3%, and PyMuPDF find_tables gets 100.0% (a tie with the best).
- It starts in 0.078 s, vs 7.989 s for Docling. It leaves 0 of 12 running header, footer and watermark pieces in the text; Docling leaves 3.
- Scanned pages: with an OCR engine installed it finds 1.0 of the words on our scanned page. In a plain install with no OCR it finds 0.0.
- Web pages: doc2md-lite cuts 85.4% of the tokens vs the raw HTML. Docling cuts 82.3%, MarkItDown 78.3%.

![Benchmark chart](https://tidybytetools.com/benchmarks/charts/pdf-cold-start.png)

All numbers, charts, losses and how to rerun it: [tidybytetools.com/benchmarks](https://tidybytetools.com/benchmarks/). Benchmark run: 2026-12-21 17:01 UTC.

## Links

- **[Website](https://tidybytetools.com/tools/doc2md/?utm_source=github&utm_medium=readme&utm_campaign=doc2md-lite)** — product page with prices and options
- **[Apify (no-install cloud version)](https://apify.com/tidybytetools/doc-to-markdown?ref=readme)** — pay only for what you use
- **[Pro version on Gumroad](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=doc2md-lite)** — Word files, folders, RAG chunks, page ranges

<!-- mcp-name: io.github.tidybytetools/doc2md-lite -->
<!-- mcp-name: com.tidybytetools/doc2md-lite -->

## Install

```
pip install doc2md-lite
```

The basic install is small. The MCP server for your AI app is optional and needs the `mcp` extra, which pulls in a bigger package:

```
pip install "doc2md-lite[mcp]"
```

Or use pipx, which keeps it in its own space:

```
pipx install doc2md-lite
```

Want the newest code from GitHub instead?

```
pip install git+https://github.com/tidybytetools/doc2md-lite
```

## Use it

```
doc2md-lite report.pdf                 # writes report.md
doc2md-lite page.html -o page.md
doc2md-lite report.pdf -o -            # print the Markdown on screen
doc2md-lite report.pdf --tables lines  # only tables with border lines (old default)
doc2md-lite report.pdf --page-breaks   # insert <!-- page N --> before each PDF page
doc2md-lite scan.pdf --ocr tesseract    # pick the OCR engine for scanned pages
```

Example run:

```
Saved: report.md  (4 headings, 1 tables)
```

What you get from a PDF:

```
# Spring Store Report

Our team checked every store in March. Most stores met the new goal...

## Sales by region

| Region | Stores | Sales |
| --- | --- | --- |
| North | 12 | $48,200 |
| South | 9 | $39,950 |
```

What it keeps: headings (found by font size and bold in PDFs), paragraphs, bullet and numbered lists, tables, and in HTML also bold, italic, links and code blocks. From web pages it drops scripts, styles, menus and footers.

When you run it in a terminal it ends with one short line about the paid version. `--quiet` turns it off, and it never shows when output is piped or redirected.

### What it does with PDF pages

- **Cheap check of every page first.** It looks at how much text the page has, how much of it is covered by images, and how many characters are broken. Only pages that fail get extra work. Normal text pages stay on the fast path.
- **OCR only for scanned pages, and only if you want it.** Install `pip install "doc2md-lite[ocr]"` (RapidOCR), or have the `tesseract` program on your PATH, and scanned pages are read too. Without either, they are skipped and listed. The basic install stays small either way. `--ocr off` turns it off.
- **Two-column pages are read column by column** (left column, then right), with a full-width title first.
- **Running headers, footers, page numbers and watermarks are removed** (text that repeats at the top or bottom of pages, `Page 3`, `3 of 9`, and big turned or very light text such as `DRAFT`). `--keep-headers` keeps them.
- **Tables with no border lines are found** from how the words line up (default `--tables auto`). If [PyMuPDF](https://github.com/pymupdf/PyMuPDF) happens to be installed, it is asked as a second opinion on pages that look like a table we could not read. `--no-table-fallback` turns that off.

## Known limits

- **Scanned PDFs need an OCR engine** (see above). OCR'd text comes back as paragraphs, without headings.
- **Headings in PDFs are a best guess** from font size and bold. Odd layouts may need a quick fix.
- **Unusual layouts** (three or more uneven columns, text wrapped around pictures) can still come out in the wrong order.
- **One file at a time.** No folders, no page ranges, no Word files, no RAG chunks. The paid version has those.
- **Files only.** It does not download web pages. Save the page first.

## Lite vs paid

| | lite (free) | [doc2md](https://tidybyte.gumroad.com/l/frlkv?utm_source=github&utm_medium=readme&utm_campaign=doc2md-lite) |
|---|---|---|
| Text PDF and HTML to Markdown | yes | yes |
| Tables kept as Markdown tables | yes | yes |
| Word (.docx), with bold, italic, links and lists | no | yes |
| RAG chunks (JSONL with page, heading path, size and overlap) | no | yes |
| Whole folders, sub-folders too | no | yes |
| Page ranges and password-protected PDFs | no | yes |

## Keeps PDF tables as Markdown tables

When a PDF is turned into plain text, a table becomes lines of spaced-out words, and empty cells disappear. doc2md-lite finds the table and writes it as a Markdown table, with empty cells kept in place.

Sample file: `tests/fixtures/bench/07-ruled-empty-cells.pdf` from this repo.

Before, plain text from the PDF (`pdftotext -layout`):

```text
Plan

       Task         Owner   Due      Notes

       Draft spec   Ana              Waiting on legal

       Review               Dec 14

       Ship         Lee     Dec 20   Needs QA

       Retro
```

After, a real run of `doc2md-lite 07-ruled-empty-cells.pdf -o -`:

```markdown
Plan

| Task | Owner | Due | Notes |
| --- | --- | --- | --- |
| Draft spec | Ana |  | Waiting on legal |
| Review |  | Dec 14 |  |
| Ship | Lee | Dec 20 | Needs QA |
| Retro |  |  |  |
```

The empty Owner, Due and Notes cells stay empty, so each value stays in its own column. Tables with no border lines are found too (see Known limits for hard layouts).

## Install size and dependencies

| Tool (version installed) | Install size on disk | Packages installed |
| --- | --- | --- |
| md-chunk-lite 1.2.1 | 14 MB | 1 (no dependencies) |
| doc2md-lite 1.3.1 | 76 MB | 12 |
| camelot-py 2.3.0 | 394 MB | 14 |
| markitdown[all] 0.1.10 | 398 MB | 52 |
| marker-pdf 2.2.1 | 722 MB | 67 |
| docling 2.159.2 | 6.5 GB | 127 |

How we measured (Dec 29, 2026, Debian GNU/Linux 13, Python 3.13.5, x86-64): each tool was installed on its own with `pip install --no-cache-dir` into a fresh virtual environment. "Install size" is `du -sh` of that environment's `site-packages` folder, and "Packages installed" is the number of lines from `pip list`, not counting pip itself. Both numbers include pip's own files in the folder (about 14 MB), which is why md-chunk-lite shows 14 MB even though it has no dependencies. Sizes cover installed packages only, not models that some tools download the first time they run. On Linux, docling's default install pulls in GPU (CUDA) builds of PyTorch, which is most of its size. The bigger tools do more than ours: they read more file types, and some use AI models for layout and OCR. Our tools are small and focused on one job each.

## Other good free tools

Pick what fits you. [MarkItDown](https://github.com/microsoft/markitdown) reads many more file types. [pandoc](https://pandoc.org/) is great for Word and HTML but does not read PDFs. [pymupdf4llm](https://github.com/pymupdf/RAG) is fast on PDFs but uses the AGPL license. doc2md-lite is small, MIT, keeps PDF tables as tables, and has an MCP server built in.

## Use it with your AI app (MCP)

There is a small free MCP server (it needs the `mcp` extra: `pip install "doc2md-lite[mcp]"`, or just use the `uvx` command below). It gives your AI app one tool, `convert_to_markdown`. No API key or account is needed. It needs [uv](https://docs.astral.sh/uv/), which gives you the `uvx` command.

Run it by hand to check it starts (it waits quietly for an app to talk to it):

```
uvx --from "doc2md-lite[mcp]" doc2md-lite-mcp
```

Pick your app below and copy the block. Restart the app after you save.

### Claude Desktop

Open **Settings > Developer > Edit Config**. That opens `claude_desktop_config.json`. Add this:

```json
{
  "mcpServers": {
    "doc2md-lite": {
      "command": "uvx",
      "args": ["--from", "doc2md-lite[mcp]", "doc2md-lite-mcp"]
    }
  }
}
```

If Claude says it can't find `uvx`, run `which uvx` (Mac/Linux) or `where uvx` (Windows) and put that full path in `"command"`.

### Cursor

Put the same block in `~/.cursor/mcp.json` (all projects) or `.cursor/mcp.json` (one project):

```json
{
  "mcpServers": {
    "doc2md-lite": {
      "command": "uvx",
      "args": ["--from", "doc2md-lite[mcp]", "doc2md-lite-mcp"]
    }
  }
}
```

### VS Code

VS Code uses `servers`, not `mcpServers`. Put this in `.vscode/mcp.json` in your project, or run **MCP: Open User Configuration** to use it everywhere:

```json
{
  "servers": {
    "doc2md-lite": {
      "type": "stdio",
      "command": "uvx",
      "args": ["--from", "doc2md-lite[mcp]", "doc2md-lite-mcp"]
    }
  }
}
```

Or add it with one command:

```
code --add-mcp '{"name":"doc2md-lite","type":"stdio","command":"uvx","args":["--from","doc2md-lite[mcp]","doc2md-lite-mcp"]}'
```

### Cline

In the Cline panel, click the **MCP Servers** icon, open **Configure**, then click **Configure MCP Servers**. Add this inside `mcpServers`:

```json
{
  "mcpServers": {
    "doc2md-lite": {
      "command": "uvx",
      "args": ["--from", "doc2md-lite[mcp]", "doc2md-lite-mcp"],
      "disabled": false,
      "autoApprove": []
    }
  }
}
```

### Codex

One command:

```
codex mcp add doc2md-lite -- uvx --from "doc2md-lite[mcp]" doc2md-lite-mcp
```

Or add this to `~/.codex/config.toml`:

```toml
[mcp_servers.doc2md-lite]
command = "uvx"
args = ["--from", "doc2md-lite[mcp]", "doc2md-lite-mcp"]
```

### Gemini CLI

This repo is also a Gemini CLI extension. Install it with:

```
gemini extensions install https://github.com/tidybytetools/doc2md-lite
```

Tool: `convert_to_markdown(path, tables="auto", output_path="")`. It returns the Markdown text. If you set `output_path`, it saves the file there and returns the path instead.

## Use it in GitHub Actions

Turn the PDFs and web pages in your repo into Markdown on every push. Markdown is easy to search, easy to read in a pull request, and easy for AI tools to use.

```yaml
name: Docs to Markdown
on: [push, pull_request]
permissions:
  contents: read
jobs:
  markdown:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: tidybytetools/doc2md-lite@v1
        with:
          files: docs/**/*.pdf
          output-dir: markdown
          artifact-name: docs-markdown   # download the .md files from the run page
```

**Keep Markdown copies in sync.** Do you commit a `.md` copy next to each PDF? Use check mode. The step fails, on the right file, when a copy is missing or out of date. It never writes anything in check mode.

```yaml
      - uses: tidybytetools/doc2md-lite@v1
        with:
          files: docs/**/*.pdf
          check: "true"
```

To make the copies, run `doc2md-lite your.pdf` on your computer, or run the action without `check` and commit what it wrote. Use the same doc2md-lite version in both places so the output matches. The action installs fixed versions of pdfplumber and Beautiful Soup, so the same file always gives the same Markdown.

It runs the code in the same tag you pick. No API key, no account, and your files are not sent anywhere outside GitHub. It works on Linux, Windows and Mac runners. Scanned PDF pages (just a picture, no text) are skipped with a warning. Set `fail-on-scanned: "true"` to fail on them instead.

### Inputs

| Input | Default | What it does |
|---|---|---|
| `files` | `**/*.pdf` | Which files to convert (.pdf, .html, .htm). Glob patterns, one per line or split by commas. |
| `exclude` | `node_modules/**`, `**/node_modules/**`, `vendor/**` | Patterns to skip. |
| `output-dir` | (empty) | Folder for the Markdown. It copies the folder layout. Empty saves each `.md` next to its file. |
| `tables` | `auto` | PDF tables: `auto` (with borders or lined up by spaces), `lines` (borders only), `text` (same as auto), or `off`. |
| `check` | `false` | Only check. Fail if a Markdown copy is missing or out of date. |
| `fail-on-scanned` | `false` | Fail when a PDF has scanned pages with no text. |
| `fail-if-no-files` | `true` | Fail when no files match. |
| `artifact-name` | (empty) | If set, upload the Markdown as an artifact with this name. Needs `output-dir`. Hidden folders like `.github/` are included. |
| `python-version` | (empty) | Python to set up. Empty uses the runner's Python (3.10 or newer). |

### Outputs

| Output | What it is |
|---|---|
| `files` | How many PDF and HTML files matched. |
| `converted` | How many were converted (or checked) with no errors. |
| `changed` | How many Markdown files are new or changed. In check mode, how many are missing or out of date. |
| `scanned-files` | How many PDFs have scanned pages. |
| `output-dir` | The output folder. |

The run page also gets a short report with one row per file: where the Markdown went, and how many headings and tables it found.

## For AI agents

- **Use when:** you have a local PDF with real text (you can select the words) or a saved HTML file, and you want Markdown to read or store.
- **Don't use when:** the PDF is a scan, the file is .docx, or you need many files or chunks with page numbers. Use the paid version for those.
- **Input:** a file path, plus optional `tables` (`auto`, `lines`, `text`, `off`).
- **Output:** Markdown text. Tables are Markdown tables with the first row as the header.
- CLI exit code is 0 on success and 1 on error (message on stderr, or `{"ok": false, "error": ...}` with `--json`). See also [`llms.txt`](https://github.com/tidybytetools/doc2md-lite/blob/main/llms.txt).

## Python

```python
from doc2md_lite import convert
md, info = convert("report.pdf")   # info: type, tables, headings, scanned_pages, ocr_pages, flagged_pages, removed

from doc2md_lite import triage
triage("report.pdf")   # per page: chars, image_ratio, replacement_ratio, flag ("", "scanned" or "garbled")
```

## Tests

```
pip install pdfplumber beautifulsoup4 reportlab "mcp<2"
python3 -m unittest discover tests
```

## Use it hosted / no install

- **Free web tool, no install:** [Free PDF and web page to Markdown tool in your browser](https://tidybytetools.com/tools/doc2md/). It runs in your browser.
- **Hosted API on Apify, no install:** [PDF Text Extractor and PDF to Markdown on Apify](https://apify.com/tidybytetools/doc-to-markdown?ref=readme). Convert PDFs, Word files and web pages to Markdown or text in the cloud, with no install.
- **Local and free:** this package, on your own computer.

## FAQ

**What files does the free version read?**
Text PDFs and saved HTML pages. Scanned (picture-only) PDF pages are read only if you add OCR (`pip install "doc2md-lite[ocr]"` or tesseract); otherwise they are skipped. It does not read Word files.

**Do my files leave my computer?**
No. The tool runs on your computer. Nothing is uploaded.

**How is this different from the Pro version?**
Pro adds Word (.docx), whole folders, page ranges, password-protected PDFs, and RAG chunks. See the comparison table above.

**Does it work with AI apps?**
Yes. It includes a free MCP server for Cursor, Claude Desktop, and other MCP apps. No API key.
## License

MIT. See `LICENSE`.
