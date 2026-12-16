"""Free MCP server for doc2md-lite (stdio).

Run:  uvx --from git+https://github.com/tidybytetools/doc2md-lite doc2md-lite-mcp
"""
import os
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations
from typing import Annotated
from pydantic import Field
import doc2md_lite as lite

mcp = FastMCP("doc2md-lite")


@mcp.tool(
    title="Convert PDF or HTML to Markdown",
    annotations=ToolAnnotations(
        title="Convert PDF or HTML to Markdown",
        readOnlyHint=False,      # writes a file when output_path is set
        destructiveHint=True,    # replaces the file at output_path if it exists
        idempotentHint=True,     # same input gives the same output
        openWorldHint=False,     # local files only, no network
    ),
)
def convert_to_markdown(
    path: Annotated[str, Field(description="Full path to a .pdf or .html file on this computer.")],
    tables: Annotated[str, Field(description="How to find tables in a PDF: \"auto\" (default) finds tables with border lines and tables lined up by spaces, \"lines\" only tables with border lines, \"text\" is the same as auto, \"off\" gives plain text.")] = "auto",
    output_path: Annotated[str, Field(description="Optional. If set, the Markdown is saved to this path and the path is returned, and an existing file there is replaced. Leave empty to write nothing and get the Markdown back as text.")] = "",
) -> str:
    """Turn a local text PDF or saved HTML file into clean Markdown.

    Use this when you want to read, quote, summarize or index a document as text,
    for example before RAG chunking or pasting into a prompt. Tables are kept as
    Markdown tables. Scanned PDF pages are read with OCR only if an OCR engine is installed (the [ocr] extra or tesseract),
    for live web URLs (save the page as .html first), or when you only need the
    tables as CSV data (use a PDF table extractor instead).

    path: full path to a .pdf or .html file on this computer.
    tables: PDF tables. "auto" (default) finds tables with border lines and tables lined up
    by spaces, "lines" only tables with border lines, "text" is the same as auto, "off" gives plain text.
    output_path: optional. If set, the Markdown is saved there and that path is returned.
    An existing file at that path is replaced. If empty, nothing is written and the
    Markdown text is returned.

    Tables come back as Markdown tables. Running headers, footers, page numbers and watermarks are removed. Two-column pages are read column by column.
    Scanned (image-only) PDF pages are skipped unless an OCR engine is installed.
    """
    path = os.path.expanduser(path)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"file not found: {path}")
    if tables not in ("auto", "lines", "text", "off"):
        raise ValueError("tables must be auto, lines, text or off")
    md, _info = lite.convert(path, tables)
    if output_path:
        output_path = os.path.expanduser(output_path)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(md)
        return output_path
    return md


def main():
    mcp.run()


if __name__ == "__main__":
    main()
