"""
Extract plain text, Markdown, and structured entities from images or PDFs
using the FilePipe Batch OCR REST API (https://filepipe.work/image-to-text).

Usage:
    export FILEPIPE_API_KEY="your_api_key_here"
    python image_to_text.py screenshot.png receipt.jpg
"""

import json
import mimetypes
import os
import sys
from pathlib import Path
import requests

API_URL = "https://filepipe.work/api/v1/image-to-text"


def extract_text_from_images(file_paths: list[str]) -> dict:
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
            mime_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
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
        print("Usage: python image_to_text.py <image1.png> [image2.jpg ...]")
        sys.exit(1)

    data = extract_text_from_images(sys.argv[1:])
    print(json.dumps(data, indent=2, ensure_ascii=False))

    # Save extracted text for each processed file if present in the response
    for idx, item in enumerate(data.get("results", []), start=1):
        text = item.get("text") or item.get("result", {}).get("text")
        if text:
            source_name = Path(item.get("filename", f"ocr_{idx}")).stem
            out_path = Path(f"{source_name}.txt")
            out_path.write_text(text, encoding="utf-8")
            print(f"Saved text -> {out_path}")


if __name__ == "__main__":
    main()
