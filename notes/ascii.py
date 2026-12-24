#!/usr/bin/env python3
"""ascii.py IMAGE [cols] [x0 y0 x1 y1] -- print a coarse character map of an image (blind layout check)."""
import sys
from PIL import Image

im = Image.open(sys.argv[1]).convert("RGB")
cols = int(sys.argv[2]) if len(sys.argv) > 2 else 110
if len(sys.argv) > 6:
    im = im.crop(tuple(int(v) for v in sys.argv[3:7]))
w, h = im.size
rows = max(1, int(cols * h / w * 0.5))
sm = im.resize((cols, rows), Image.BILINEAR)
q = sm.quantize(colors=14, method=Image.MEDIANCUT)
pal = q.getpalette()[: 14 * 3]
chars = "#@%&8XOo+=~-:. "
order = sorted(range(14), key=lambda i: sum(pal[i * 3 : i * 3 + 3]))
cm = {idx: chars[k] for k, idx in enumerate(order)}
px = q.load()
for y in range(rows):
    print("".join(cm.get(px[x, y], "?") for x in range(cols)))
print("legend dark->light:", " ".join(f"{cm[i]}=#{pal[i*3]:02x}{pal[i*3+1]:02x}{pal[i*3+2]:02x}" for i in order))
