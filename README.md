# Markdown to PDF Converter

A single-file Python script that converts Markdown files to PDF while preserving formatting.

## Quick Start

```bash
uv run md_to_pdf_agent.py input.md
uv run md_to_pdf_agent.py input.md -o output.pdf
```

## Usage

```bash
uv run md_to_pdf_agent.py INPUT [-o OUTPUT]
```

**Arguments:**
- `INPUT` — Path to the input Markdown file
- `-o OUTPUT` — Output PDF path (default: same name as input with `.pdf` extension)

## Examples

Convert `document.md` to `document.pdf`:
```bash
uv run md_to_pdf_agent.py document.md
```

Convert with custom output name:
```bash
uv run md_to_pdf_agent.py document.md -o my_output.pdf
```

## Embedding Images

Add images to your Markdown using standard syntax:

```markdown
![Alt text](image.jpg)
![Profile Photo](profile.png)
```

**Image placement:**
- Store image files in the **same directory** as your Markdown file
- Use relative paths in the Markdown (e.g., `profile.jpg`, not `/full/path/to/profile.jpg`)
- Supports: `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg`

**Example:**
```markdown
# John Doe

![Profile Photo](profile.jpg)

**Senior Engineer**
```

Images are automatically embedded in the PDF at their natural size (max 150px width). File size increases proportionally to image size.

## Supported Markdown Features

✓ Headings (h1–h6)
✓ Bold, italic, strikethrough
✓ Ordered and unordered lists
✓ Nested lists
✓ Code blocks (with syntax highlighting)
✓ Inline code
✓ Tables
✓ Blockquotes
✓ Links
✓ Images
✓ Horizontal rules
✓ Fenced code with language tags

## PDF Styling

The converter applies professional formatting:
- Clean sans-serif font (Segoe UI / system default)
- Proper heading hierarchy with distinct sizes
- Code blocks with left border accent
- Table borders and alternating row shading
- Blockquote styling with left border
- Optimized spacing and margins for readability

## Requirements

- Python ≥ 3.11
- uv (Astral's Python package manager)

Dependencies are declared inline (PEP 723) — uv handles everything:
```bash
uv run md_to_pdf_agent.py ...
```

No manual pip install or virtualenv needed.

## Architecture

Single-file uv script with inline dependency metadata. Dependencies:
- `markdown` — Markdown parsing with extensions (tables, fenced code, etc.)
- `weasyprint` — HTML-to-PDF rendering
- `pygments` — Syntax highlighting for code blocks
