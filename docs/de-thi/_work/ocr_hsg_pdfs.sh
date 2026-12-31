#!/bin/bash
set -e
cd /home/judge/onlinejudge/docs/de-thi/hsg
mkdir -p img ocr
for f in 2015 2016 2017 2018 2020 2018_2020_2021_2022 2023_2024 2025_2026; do
  rm -f img/${f}-*.png
  pdftoppm -r 180 -png "$f.pdf" "img/${f}"
  : > "ocr/${f}.txt"
  for p in img/${f}-*.png; do
    echo "===== PAGE $p =====" >> "ocr/${f}.txt"
    tesseract "$p" stdout -l vie --psm 6 2>/dev/null >> "ocr/${f}.txt" || true
  done
  echo "done $f: $(ls img/${f}-*.png | wc -l) pages"
done
