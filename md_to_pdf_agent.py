# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "markdown",
#   "weasyprint",
#   "pygments",
# ]
# ///

import argparse
import sys
from markdown import Markdown
from weasyprint import HTML, CSS
from pathlib import Path

class MarkdownToPDFArgs:
    input_file: str
    output_file: str

def convert_md_to_pdf(args: MarkdownToPDFArgs) -> str:
    """Convert Markdown file to PDF, preserving formatting."""

    input_path = Path(args.input_file).resolve()
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {args.input_file}")

    # Read markdown
    md_content = input_path.read_text(encoding='utf-8')

    # Convert to HTML with extensions for better formatting
    md = Markdown(extensions=[
        'tables',
        'fenced_code',
        'codehilite',
        'extra',
        'toc',
    ])
    html_content = md.convert(md_content)

    # Wrap in HTML with PDF-optimized styling
    full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
            font-size: 11px;
            line-height: 1.35;
            color: #333;
            background: white;
            padding: 20px 25px;
            max-width: 900px;
        }}
        h1, h2, h3, h4, h5, h6 {{
            margin-top: 10px;
            margin-bottom: 6px;
            font-weight: 600;
            line-height: 1.2;
        }}
        h1 {{ font-size: 18px; border-bottom: 1.5px solid #ddd; padding-bottom: 6px; }}
        h2 {{ font-size: 14px; }}
        h3 {{ font-size: 12px; }}
        h4 {{ font-size: 11px; font-weight: 700; }}
        p {{ margin-bottom: 6px; }}
        ul, ol {{ margin-left: 18px; margin-bottom: 6px; }}
        li {{ margin-bottom: 2px; }}
        code {{
            background: #f4f4f4;
            padding: 1px 4px;
            border-radius: 2px;
            font-family: 'Courier New', monospace;
            font-size: 0.85em;
        }}
        pre {{
            background: #f4f4f4;
            padding: 8px;
            border-left: 3px solid #0066cc;
            overflow-x: auto;
            margin: 6px 0;
            border-radius: 3px;
            font-size: 0.9em;
            line-height: 1.2;
        }}
        pre code {{ background: none; padding: 0; }}
        blockquote {{
            border-left: 3px solid #0066cc;
            margin-left: 0;
            padding-left: 12px;
            color: #666;
            margin: 6px 0;
            font-style: italic;
            font-size: 0.95em;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 6px 0;
            font-size: 0.9em;
        }}
        th, td {{
            border: 0.5px solid #ddd;
            padding: 4px 6px;
            text-align: left;
        }}
        th {{ background: #f8f8f8; font-weight: 600; }}
        a {{ color: #0066cc; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        img {{ max-width: 150px; height: auto; margin: 6px 0; border-radius: 4px; }}
        hr {{ border: none; border-top: 0.5px solid #ddd; margin: 10px 0; }}
        .toc {{ background: #f9f9f9; padding: 8px; margin: 6px 0; border-radius: 3px; font-size: 0.9em; }}
    </style>
</head>
<body>
    {html_content}
</body>
</html>"""

    # Render to PDF with base URL for image resolution
    HTML(string=full_html, base_url=str(input_path.parent) + '/').write_pdf(args.output_file)
    return f"✓ Converted {args.input_file} → {args.output_file}"

def main():
    parser = argparse.ArgumentParser(
        description="Convert Markdown file to PDF with preserved formatting"
    )
    parser.add_argument(
        "input",
        help="Input Markdown file"
    )
    parser.add_argument(
        "-o", "--output",
        help="Output PDF file (default: input filename with .pdf extension)"
    )
    args = parser.parse_args()

    output = args.output or args.input.rsplit('.', 1)[0] + '.pdf'

    convert_args = MarkdownToPDFArgs()
    convert_args.input_file = args.input
    convert_args.output_file = output

    result = convert_md_to_pdf(convert_args)
    print(result)

if __name__ == "__main__":
    main()
