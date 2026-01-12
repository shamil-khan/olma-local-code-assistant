#!/bin/bash
#!/bin/bash
for epub in "$(find . -name '*.epub')"; do
    outfile="$(basename "$epub" .epub).txt"
    mkdir -p books/book_texts
    echo "Extracting: $epub"
    python3 <<EOF
import sys
import os
from epubreader import read_epub

epub_path = "$epub"
out_path = "books/book_texts/$outfile"
try:
    book = read_epub(epub_path)
    text = ""
    for item in book.get_items():
        ctype = item.get_content_type()
        if ctype in ('application/xhtml+xml', 'text/html'):
            text += item.get_content().decode('utf-8', errors='ignore')
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
except Exception as e:
    print(f"Error processing {epub_path}: {e}", file=sys.stderr)
EOF
done