#!/usr/bin/env python3
from PIL import Image
im = Image.open("/tmp/mang2c/imgs/img-002.png").convert("L")
px = im.load()
cols = [(540, 595), (602, 658), (665, 720), (726, 781)]
rows = [(88, 144), (151, 206), (214, 268), (274, 330)]
codes = [
    [3, 1, 1, 3, 1],
    [0, 2, 3, 2, 2],
    [2, 0, 2, 0, 1],
    [1, 3, 1, 3, 1],
]
for r, (y0, y1) in enumerate(rows):
    out = []
    for c, (x0, x1) in enumerate(cols):
        xm = (x0 + x1) // 2
        ym = (y0 + y1) // 2
        pts = {
            "T": px[xm, y0 + 10],
            "B": px[xm, y1 - 10],
            "L": px[x0 + 10, ym],
            "R": px[x1 - 10, ym],
        }
        pat = "".join(k for k, v in pts.items() if v < 128)
        # average darkness
        dark = sum(1 for y in range(y0 + 4, y1 - 4) for x in range(x0 + 4, x1 - 4) if px[x, y] < 128)
        out.append(f"{codes[r][c]}:{pat or 'WHITE'}({dark})")
    print("row", r + 1, out)
