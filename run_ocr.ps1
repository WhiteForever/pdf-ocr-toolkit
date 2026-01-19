
# One-click OCR for Windows (PowerShell)

$WorkDir = "input_pdfs"
# Example:
# $WorkDir = "E:\123"

python ocr_pdf_folder.py --input $WorkDir --lang chi_sim --optimize 0

Read-Host "Press Enter to exit"
