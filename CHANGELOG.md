# Changelog

What changed in doc2md-lite, newest first.

## 1.3.0 - 2026-12-15

Better PDF output, measured on the public [benchmark](https://github.com/tidybytetools/benchmark) cases (tests built from them are in `tests/test_bench_cases.py`):

- **Two-column pages are read in the right order** (XY-cut on word positions: left column, then right column, full-width title first).
- **Running headers, footers, page numbers and watermarks are removed** by default (lines that repeat at the top or bottom of pages, `Page N`, `N of M`, big turned or very light text). `--keep-headers` keeps them.
- **Tables with no border lines are found** from how the words line up. New default `--tables auto`; `--tables lines` gives the old behaviour. If PyMuPDF is installed it is used as a second opinion on hard pages (`--no-table-fallback` turns it off).
- **Cheap per-page triage** (text amount, image cover, broken characters) and **OCR only for flagged pages**, as an optional extra: `pip install "doc2md-lite[ocr]"` (RapidOCR) or the `tesseract` program if it is on PATH. The basic install does not change. New `--ocr` option and `triage()` function; `info` now has `ocr_pages`, `flagged_pages` and `removed`.
- Words in tightly set PDFs keep their spaces (word gap tolerance now follows the font size).

- **Much smaller install.** The `mcp` package is now an optional extra: `pip install "doc2md-lite[mcp]"`. The basic install no longer pulls in about 30 MB of MCP code. The MCP server works the same when the extra is installed. Without it, `doc2md-lite-mcp` prints what to install and stops.
- MCP app setups now start the server with `uvx --from "doc2md-lite[mcp]" doc2md-lite-mcp`. The old short command `uvx doc2md-lite mcp` prints the install hint instead of starting.

## 1.2.5 - 2026-12-02

- Every argument of the MCP tools now has a plain description, so AI helpers know what to send. No other changes.

## 1.2.4 - 2026-12-02

- Links now point to tidybytetools.com. The package is also listed in the MCP Registry as `com.tidybytetools/doc2md-lite`, under our own domain. No code changes.

## 1.2.3 - 2026-12-02

- MCP Registry listing: plainer description, an icon, and links to the hosted paid version ([Apify](https://apify.com/tidybytetools/doc-to-markdown?ref=mcp-registry)). No code changes.

## 1.2.2 - 2026-11-09

- Shorten the GitHub Action description to under 125 characters so the Action can be listed on the GitHub Marketplace.

## 1.2.1 - 2026-11-09

- Point Homepage, Documentation, and the MCP Registry websiteUrl at the official product page on [tidybytetools.github.io](https://tidybytetools.github.io/tools/doc2md/).
- README: add a clear Links section (Website, Apify cloud version where it exists, Pro on Gumroad) and a short FAQ.

## 1.2.0 - 2026-11-09

- Fix: if the Markdown was saved under a hidden folder like `.github/`, the artifact upload said no files were found. The upload now includes those folders.
- New: a GitHub Action (`action.yml`). Add `uses: tidybytetools/doc2md-lite@v1` to a workflow to turn the PDF and HTML files in your repo into Markdown.
- Check mode (`check: "true"`) fails the step when a committed Markdown copy is missing or out of date.
- The action warns about scanned PDF pages, can upload the Markdown as an artifact, and writes a report to the run page.
- The command-line tool and MCP server did not change.

## 1.1.1 - 2026-11-04

- Fix: installing from the MCP Registry now starts the MCP server. Before, it started the plain command-line tool by mistake.
- New: `doc2md-lite mcp` starts the MCP server. `uvx doc2md-lite mcp` works too. The old `doc2md-lite-mcp` command still works.
- To read a file that is named `mcp`, use `./mcp`.

## 1.1.0 - 2026-11-04

- MCP tool now has safety labels (tool annotations) so AI apps know what it does:
  readOnlyHint false, destructiveHint true, idempotentHint true, openWorldHint false.
- The tool description now says when to use it and when not to.
- Needs mcp 1.10 or newer.

## 1.0.0 - 2026-11-04

- First release.
- Turns a text PDF or a saved HTML page into clean Markdown. Tables stay Markdown tables.
- Free MCP server, `doc2md-lite-mcp`, with one tool, `convert_to_markdown`.
- You can install it from PyPI with `pip install doc2md-lite`.
