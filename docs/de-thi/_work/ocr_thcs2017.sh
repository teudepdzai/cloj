#!/bin/bash
set -e
SRC="/mnt/c/Users/Admin/Downloads/Đề THCS 2017 DD - VNOJ_ VNOI Online Judge.pdf"
OUT=/tmp/thcs2017
rm -rf "$OUT"
mkdir -p "$OUT"
pdfinfo "$SRC" | head -20
pdftoppm -r 200 -png "$SRC" "$OUT/p"
for f in "$OUT"/p-*.png; do
  base=$(basename "$f" .png)
  tesseract "$f" "$OUT/$base" -l vie --psm 3 2>/dev/null
done
cat "$OUT"/p-*.txt > "$OUT/all.txt"
wc -l "$OUT/all.txt"
ls "$OUT"/*.png
