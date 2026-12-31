#!/bin/bash
SRC="/mnt/c/Users/Admin/Downloads/Bài tập mảng 2c DD - VNOJ_ VNOI Online Judge.pdf"
mkdir -p /tmp/mang2c/imgs
pdfimages -list "$SRC" | awk 'NR==1 || $1==10'
rm -f /tmp/mang2c/imgs/*
pdfimages -png -f 10 -l 10 "$SRC" /tmp/mang2c/imgs/img
ls -la /tmp/mang2c/imgs/
