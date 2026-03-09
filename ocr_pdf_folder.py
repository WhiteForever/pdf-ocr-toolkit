#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Batch OCR for scanned/image PDFs -> searchable/copyable PDFs using OCRmyPDF.

Usage examples:
  python ocr_pdf_folder.py --input "D:\\pdf_ocr" --lang chi_sim+eng
  python ocr_pdf_folder.py --input . --output out --jobs 4
  python ocr_pdf_folder.py --input . --file book.pdf

Requirements:
  - ocrmypdf installed: pip install ocrmypdf
  - Tesseract installed + language packs (chi_sim / eng)
  - Ghostscript installed (Windows typically)
"""

import argparse
import os
import sys
from pathlib import Path
import subprocess
from datetime import datetime


def which(cmd: str) -> bool:
    """Return True if command is available in PATH."""
    from shutil import which as _which
    return _which(cmd) is not None


def run(cmd_list, cwd=None):
    """Run a command, streaming output to console, and return exit code."""
    print("\n> " + " ".join(cmd_list))
    proc = subprocess.Popen(
        cmd_list,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    for line in proc.stdout:
        print(line.rstrip())
    return proc.wait()


def preflight_checks(lang: str):
    # Check ocrmypdf
    if not which("ocrmypdf"):
        print("ERROR: 'ocrmypdf' not found. Install it with: pip install ocrmypdf")
        return False

    # Check tesseract
    if not which("tesseract"):
        print("ERROR: 'tesseract' not found. Please install Tesseract OCR and add it to PATH.")
        return False

    # Check languages
    try:
        out = subprocess.check_output(["tesseract", "--list-langs"], text=True, encoding="utf-8", errors="replace")
        langs = set([line.strip() for line in out.splitlines() if line.strip() and not line.lower().startswith("list of")])
    except Exception as e:
        print(f"ERROR: Failed to list tesseract languages: {e}")
        return False

    requested = set(lang.split("+")) if lang else set()
    missing = [l for l in requested if l and l not in langs]
    if missing:
        print("ERROR: Missing Tesseract language packs: " + ", ".join(missing))
        print("Installed languages are:")
        print(out)
        return False

    # Ghostscript check (Windows mostly)
    # OCRmyPDF can sometimes work without explicit gs command in PATH, but many setups need it.
    gs_ok = any(which(c) for c in ["gswin64c", "gswin32c", "gs"])
    if not gs_ok:
        print("WARNING: Ghostscript command not found in PATH (gs / gswin64c / gswin32c).")
        print("If OCR fails with a Ghostscript error, please install Ghostscript and reopen your terminal.")

    return True


def build_ocrmypdf_cmd(
    in_pdf: Path,
    out_pdf: Path,
    lang: str,
    jobs: int,
    deskew: bool,
    rotate_pages: bool,
    clean: bool,
    optimize: int,
    force_ocr: bool,
    skip_text: bool,
    output_type: str,
):
    cmd = ["ocrmypdf"]

    if lang:
        cmd += ["-l", lang]

    if jobs and jobs > 0:
        cmd += ["--jobs", str(jobs)]

    if deskew:
        cmd += ["--deskew"]
    if rotate_pages:
        cmd += ["--rotate-pages"]
    if clean:
        cmd += ["--clean"]

    if optimize is not None:
        cmd += ["--optimize", str(optimize)]

    if output_type:
        # 'pdf' or 'pdfa' (PDF/A)
        cmd += ["--output-type", output_type]

    # Behavior controls:
    if force_ocr:
        cmd += ["--force-ocr"]       # OCR even if text exists
    if skip_text:
        cmd += ["--skip-text"]       # Skip pages that already have text

    cmd += [str(in_pdf), str(out_pdf)]
    return cmd


def main():
    ap = argparse.ArgumentParser(description="Batch OCR scanned PDFs into searchable PDFs (OCRmyPDF).")
    ap.add_argument("--input", "-i", required=True, help="Input folder containing PDFs (or a single PDF path).")
    ap.add_argument("--output", "-o", default="", help="Output folder (default: <input>/ocr_out).")
    ap.add_argument("--file", "-f", default="", help="Only process one PDF file name inside input folder.")
    ap.add_argument("--lang", default="chi_sim+eng", help="Tesseract languages, e.g. chi_sim+eng (default).")
    ap.add_argument("--jobs", type=int, default=0, help="Parallel jobs (e.g. 4). 0 = OCRmyPDF default.")
    ap.add_argument("--deskew", action="store_true", help="Deskew pages.")
    ap.add_argument("--rotate-pages", action="store_true", help="Auto-rotate pages.")
    ap.add_argument("--clean", action="store_true", help="Clean pages (light denoise).")
    ap.add_argument("--optimize", type=int, default=3, choices=[0, 1, 2, 3], help="Optimization level 0-3 (default 3).")
    ap.add_argument("--output-type", default="pdf", choices=["pdf", "pdfa"], help="Output type: pdf or pdfa.")
    ap.add_argument("--force-ocr", action="store_true", help="Force OCR even if text exists.")
    ap.add_argument("--skip-text", action="store_true", default=True, help="Skip pages that already have text.")
    ap.add_argument("--no-skip-text", action="store_true", help="Do not skip pages that already have text.")
    ap.add_argument("--overwrite", action="store_true", help="Overwrite existing output PDFs.")
    args = ap.parse_args()

    input_path = Path(args.input).expanduser().resolve()

    # Defaults that work well for scanned books:
    # If user didn't explicitly set these flags, keep them off unless they ask.
    # But many people want them, so we enable them by default if no flags specified.
    # We'll detect whether user provided any of these flags.
    user_set_any = any([args.deskew, args.rotate_pages, args.clean])
    deskew = args.deskew or (not user_set_any)        # default ON
    rotate_pages = args.rotate_pages or (not user_set_any)  # default ON
    clean = args.clean or False                        # default OFF (can slow down)

    if not preflight_checks(args.lang):
        sys.exit(2)

    if input_path.is_file():
        pdf_list = [input_path]
        base_in_dir = input_path.parent
    else:
        base_in_dir = input_path
        if not base_in_dir.exists():
            print(f"ERROR: input path does not exist: {base_in_dir}")
            sys.exit(2)

        if args.file:
            candidate = base_in_dir / args.file
            if not candidate.exists():
                print(f"ERROR: file not found: {candidate}")
                sys.exit(2)
            pdf_list = [candidate]
        else:
            pdf_list = sorted(base_in_dir.glob("*.pdf"))

    if not pdf_list:
        print("No PDF files found.")
        sys.exit(0)

    out_dir = Path(args.output).expanduser().resolve() if args.output else (base_in_dir / "ocr_out")
    out_dir.mkdir(parents=True, exist_ok=True)

    log_path = out_dir / f"ocr_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    print(f"Output folder: {out_dir}")
    print(f"Log file: {log_path}")

    ok = 0
    fail = 0

    with open(log_path, "w", encoding="utf-8") as log:
        for in_pdf in pdf_list:
            out_pdf = out_dir / (in_pdf.stem + "_ocr.pdf")

            if out_pdf.exists() and not args.overwrite:
                msg = f"SKIP (exists): {out_pdf.name}"
                print(msg)
                log.write(msg + "\n")
                ok += 1
                continue

            cmd = build_ocrmypdf_cmd(
                in_pdf=in_pdf,
                out_pdf=out_pdf,
                lang=args.lang,
                jobs=args.jobs,
                deskew=deskew,
                rotate_pages=rotate_pages,
                clean=clean,
                optimize=args.optimize,
                force_ocr=args.force_ocr,
                skip_text=(False if getattr(args, 'no_skip_text', False) else args.skip_text),
                output_type=args.output_type,
            )

            print(f"\n=== Processing: {in_pdf.name} -> {out_pdf.name} ===")
            log.write(f"\n=== {in_pdf} -> {out_pdf} ===\n")
            log.write("> " + " ".join(cmd) + "\n")

            code = subprocess.call(cmd)
            if code == 0 and out_pdf.exists():
                msg = f"OK: {out_pdf.name}"
                print(msg)
                log.write(msg + "\n")
                ok += 1
            else:
                msg = f"FAIL (exit={code}): {in_pdf.name}"
                print(msg)
                log.write(msg + "\n")
                fail += 1

    print("\nDone.")
    print(f"Success: {ok}, Failed: {fail}")
    print(f"Outputs are in: {out_dir}")
    sys.exit(0 if fail == 0 else 1)


if __name__ == "__main__":
    main()
