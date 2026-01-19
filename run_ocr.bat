@echo off
REM One-click OCR for Windows (CMD)

set WORKDIR=input_pdfs
REM Example:
REM set WORKDIR=E:S

python ocr_pdf_folder.py --input %WORKDIR% --lang chi_sim --optimize 0

pause
