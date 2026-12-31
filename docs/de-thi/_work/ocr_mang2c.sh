#!/bin/bash
set -e
SRC="/mnt/c/Users/Admin/Downloads/Bài tập mảng 2c DD - VNOJ_ VNOI Online Judge.pdf"
OUT=/tmp/mang2c
rm -rf "$OUT"
mkdir -p "$OUT"
pdftoppm -r 300 -png "$SRC" "$OUT/p"
for f in "$OUT"/p-*.png; do
  base=$(basename "$f" .png)
  tesseract "$f" "$OUT/$base" -l vie --psm 3 2>/dev/null
done
cat "$OUT"/p-*.txt > "$OUT/all.txt"
wc -l "$OUT/all.txt"
