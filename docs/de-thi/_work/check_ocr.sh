#!/bin/bash
which pdftoppm
which tesseract
tesseract --list-langs 2>&1 | head -20
python3 -c "import fitz; print('pymupdf ok')" 2>&1 | tail -2
python3 -c "import PIL; print('pillow ok')" 2>&1 | tail -2
