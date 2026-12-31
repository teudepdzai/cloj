#!/usr/bin/env python3
from PIL import Image
im = Image.open("/tmp/mang2c/imgs/img-002.png")
c = im.crop((180, 100, 470, 330))
c = c.resize((c.width * 4, c.height * 4), Image.LANCZOS)
c.save("/tmp/mang2c/crops/latgach_text.png")
im2 = Image.open("/tmp/mang2c/imgs/img-001.png")
c2 = im2.crop((180, 0, 800, 437))
c2 = c2.resize((c2.width * 2, c2.height * 2), Image.LANCZOS)
c2.save("/tmp/mang2c/crops/latgach_1_right.png")
