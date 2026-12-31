#!/bin/bash
set -e
SRC="/mnt/c/Users/Admin/Downloads"
DST="/home/judge/onlinejudge/docs/de-thi/hsg"
mkdir -p "$DST"
cp "$SRC/Đề THCS 2015 - VNOJ_ VNOI Online Judge.pdf" "$DST/2015.pdf"
cp "$SRC/Đề THCS 2016 - VNOJ_ VNOI Online Judge.pdf" "$DST/2016.pdf"
cp "$SRC/Đề THCS 2017 DD - VNOJ_ VNOI Online Judge.pdf" "$DST/2017.pdf"
cp "$SRC/Đề THCS 2018 - VNOJ_ VNOI Online Judge.pdf" "$DST/2018.pdf"
cp "$SRC/Đề THCS 2020 - VNOJ_ VNOI Online Judge.pdf" "$DST/2020.pdf"
cp "$SRC/Đề THCS TỔNG HỢP 2018, 2020, 2021, 2022 - VNOJ_ VNOI Online Judge.pdf" "$DST/2018_2020_2021_2022.pdf"
cp "$SRC/23-24 hsg9 hanoi chuyentin.pro x.pdf" "$DST/2023_2024.pdf"
cp "$SRC/kidvt_hsghanoi1.pdf" "$DST/kidvt_hsghanoi1.pdf"
cp "$SRC/đề thi hsgtp hà nội 25-26.pdf" "$DST/2025_2026.pdf"
cd "$DST"
for f in *.pdf; do
  base="${f%.pdf}"
  echo "=== $f ==="
  pdfinfo "$f" | grep -E '^(Title|Pages|Page size|CreationDate):' || true
  pdftotext -layout "$f" "${base}.txt"
  wc -l "${base}.txt"
done
