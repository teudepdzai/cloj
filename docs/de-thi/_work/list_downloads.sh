#!/bin/bash
shopt -s nullglob
for d in /mnt/c/Users/*/Downloads /mnt/c/Users/*/download /home/*/Downloads /home/*/download /home/judge/Downloads /home/judge/download /mnt/c/Users/Admin/Desktop; do
  if [ -d "$d" ]; then
    echo "DIR: $d"
    find "$d" -maxdepth 3 -type f -printf '%TY-%Tm-%Td %TH:%TM %10s %p\n' | sort
  fi
done
