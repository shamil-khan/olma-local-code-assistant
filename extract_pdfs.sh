#!/bin/bash
for pdf in "$(find . -name "*.pdf")"; do
    outfile="$(basename "$pdf" .pdf).txt"
    mkdir -p books/book_texts
    echo "Extracting: $pdf"
    python3 <<EOF
import sys
import os
from pdfplumber import PDFLoader

pdf_path = "$pdf"
out_path = "books/book_texts/$outfile"
with PDFLoader(pdf_path) as pdf:
    text = ""
    for page in pdf.pages:
        text += page.extract_text() or ""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
EOF
done