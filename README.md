# FilePipe API Examples

Minimal Python examples for the [FilePipe](https://filepipe.work) Batch REST API — convert PDF bank statements/invoices to Excel (CSV), run OCR on images/screenshots, and transcribe audio without managing heavy local dependencies.

## Features
- **PDF to Excel / CSV** ([Web Tool](https://filepipe.work/pdf-to-excel) | [Bank Statements](https://filepipe.work/bank-statement-to-excel) | [Invoices](https://filepipe.work/invoice-to-excel)): Extract aligned rows, headers, and totals from digital or scanned PDFs.
- **Image to Text OCR** ([Web Tool](https://filepipe.work/image-to-text)): Extract plain text, Markdown, or JSON entities from PNG/JPG/WebP/PDF.
- **Audio to Text** ([Web Tool](https://filepipe.work/audio-to-text)): Transcribe MP3/WAV/M4A with summaries and timestamps.
- **Zero Storage:** Files are processed in volatile RAM and discarded immediately.

## Quick Start (Python)

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Get your API key from your [FilePipe](https://filepipe.work) account and set it as an environment variable:
   ```bash
   export FILEPIPE_API_KEY="your_api_key_here"
   ```
3. Run an example:
   ```bash
   python pdf_to_excel.py statement.pdf
   python image_to_text.py screenshot.png
   ```

## License
MIT
