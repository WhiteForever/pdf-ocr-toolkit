# PDF OCR Toolkit (Windows)

> Convert **scanned / image-based PDFs** into **searchable and copyable PDFs**  
> Powered by OCRmyPDF + Tesseract OCR + Ghostscript  
> OS: Windows 10 / 11

---

## Table of Contents
- Introduction
- Features
- Project Structure
- Installation
- Usage
- Troubleshooting
- License

---

## Introduction

This project provides a stable, reusable Windows OCR solution to convert:

- Image-based / scanned PDFs  
into:
- Searchable PDFs
- Copyable text
- Original layout preserved

---

## Features

- Chinese OCR (Simplified)
- Batch folder processing
- Auto deskew & auto rotate
- One-click scripts (.bat / .ps1)

---

## ⚡ Quick Start (Recommended)

1. Create a folder in the project root: `input_pdfs/`
2. Put your scanned/image PDFs into `input_pdfs/`
3. Run `run_ocr.bat` or `run_ocr.ps1`
4. Outputs will be written to: `input_pdfs/ocr_out/`

> If you prefer a custom folder, replace it with your own path, e.g. `XX` (example: `E:\123`).

---

## Project Structure

```text
pdf-ocr-toolkit/
├─ README.md
├─ README_EN.md
├─ requirements.txt
├─ ocr_pdf_folder.py
├─ run_ocr.bat
└─ run_ocr.ps1
```

---

## Installation

1. Install Python  
2. Install Tesseract OCR (chi_sim)  
3. Install Ghostscript  
4. Install dependencies:

```powershell
pip install -r requirements.txt
```

---

## Usage

```powershell
python ocr_pdf_folder.py --input input_pdfs --lang chi_sim --optimize 0
```

Or use one-click scripts.

---

## Troubleshooting

- Tesseract not found → check PATH
- Ghostscript not found → install and add to PATH

---

## License

MIT License