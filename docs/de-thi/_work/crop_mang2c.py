#!/usr/bin/env python3
import os
from PIL import Image
SRC = "/tmp/mang2c"
OUT = "/tmp/mang2c/crops"
os.makedirs(OUT, exist_ok=True)

def crop(name, box, out):
    im = Image.open(os.path.join(SRC, name))
    w, h = im.size
    x0, y0, x1, y1 = box
    c = im.crop((x0, y0, min(x1, w), min(y1, h)))
    c.save(os.path.join(OUT, out))
    print(name, im.size, "->", out, c.size)

crop("p-08.png", (300, 2400, 2400, 3300), "p08_bottom.png")
crop("p-09.png", (300, 0, 2400, 1000), "p09_top.png")
crop("p-12.png", (300, 2400, 2400, 3300), "p12_bottom.png")
crop("p-13.png", (300, 0, 2400, 1000), "p13_top.png")
crop("p-13.png", (300, 2400, 2400, 3300), "p13_bottom.png")
crop("p-14.png", (300, 0, 2400, 1000), "p14_top.png")
