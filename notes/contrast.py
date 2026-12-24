#!/usr/bin/env python3
"""contrast.py -- worst-case WCAG contrast of each text block against the real pixels behind it.
Reads shots/rects.json: [{name, shot, rect:[l,t,r,b], color:[r,g,b]}], where shot is a screenshot taken with the text hidden."""
import json, os, sys
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shots")


def lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


bad = 0
for it in json.load(open(os.path.join(D, "rects.json"))):
    im = Image.open(os.path.join(D, it["shot"])).convert("RGB")
    l, t, r, b = [int(v) for v in it["rect"]]
    l, t, r, b = max(l, 0), max(t, 0), min(r, im.width), min(b, im.height)
    if r <= l or b <= t:
        print(f'{it["name"]:28} off-screen'); continue
    px = list(im.crop((l, t, r, b)).resize((60, 30)).getdata())
    rs = sorted(ratio(it["color"], p) for p in px)
    worst, p10, med = rs[0], rs[len(rs) // 10], rs[len(rs) // 2]
    flag = "" if p10 >= 4.5 else ("  <-- LOW" if p10 < 3 else "  <-- borderline")
    bad += p10 < 3
    print(f'{it["name"]:28} worst {worst:5.2f}  p10 {p10:5.2f}  median {med:5.2f}{flag}')
print("LOW blocks:", bad)
