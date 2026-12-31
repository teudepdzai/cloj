#!/usr/bin/env python3
import os
from PIL import Image
SRC = "/tmp/mang2c/imgs"
OUT = "/tmp/mang2c/crops"
im = Image.open(os.path.join(SRC, "img-001.png"))
print("img1", im.size)
im.resize((im.width*2, im.height*2), Image.LANCZOS).save(os.path.join(OUT, "latgach_1_2x.png"))
im2 = Image.open(os.path.join(SRC, "img-002.png"))
print("img2", im2.size)
c = im2.crop((480, 80, 800, 360))
c = c.resize((c.width*3, c.height*3), Image.LANCZOS)
c.save(os.path.join(OUT, "latgach_grid.png"))
im3 = Image.open(os.path.join(SRC, "img-003.png"))
im3.resize((im3.width*2, im3.height*2), Image.LANCZOS).save(os.path.join(OUT, "latgach_3_2x.png"))
# also page 10 rendered at full res left part
p10 = Image.open("/tmp/mang2c/p-10.png")
print("p10", p10.size)
p10.crop((450, 400, 2100, 3200)).save(os.path.join(OUT, "p10_content.png"))
