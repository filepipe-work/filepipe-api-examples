"""
Convert one or more PDF bank statements, invoices, or receipts into Excel/CSV
using the FilePipe Batch REST API (https://filepipe.work/pdf-to-excel).

Usage:
    export FILEPIPE_API_KEY="your_api_key_here"
    python pdf_to_excel.py statement.pdf invoice.pdf
"""

import json
import mimetypes
import os
import sys
from pathlib import Path
import requests

API_URL = "https://filepipe.work/api/v1/pdf-to-excel"


def convert_pdf_to_excel(file_paths: list[str]) -> dict:
    api_key = os.environ.get("FILEPIPE_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Set FILEPIPE_API_KEY environment variable first.")

    opened_files = []
    multipart = []
    try:
        for raw_path in file_paths[:20]:  # Up to 20 files per batch
            path = Path(raw_path)
            if not path.is_file():
                raise FileNotFoundError(f"File not found: {path}")
            mime_type = mimetypes.guess_type(path.name)[0] or "application/pdf"
            fh = path.open("rb")
            opened_files.append(fh)
            multipart.append(("files", (path.name, fh, mime_type)))

        response = requests.post(
            API_URL,
            headers={"x-api-key": api_key},
            files=multipart,
            timeout=120,
        )
        response.raise_for_status()
        return response.json()
    finally:
        for fh in opened_files:
            fh.close()


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_excel.py <file1.pdf> [file2.pdf ...]")
        sys.exit(1)

    data = convert_pdf_to_excel(sys.argv[1:])
    print(json.dumps(data, indent=2, ensure_ascii=False))

    # Save CSV output for each processed file if present in the response
    for idx, item in enumerate(data.get("results", []), start=1):
        csv_content = item.get("csv") or item.get("result", {}).get("csv")
        if csv_content:
            source_name = Path(item.get("filename", f"output_{idx}")).stem
            out_path = Path(f"{source_name}.csv")
            # Write UTF-8 with BOM so Microsoft Excel renders currency & Unicode cleanly
            out_path.write_text(csv_content, encoding="utf-8-sig")
            print(f"Saved CSV -> {out_path}")


if __name__ == "__main__":
    main()
