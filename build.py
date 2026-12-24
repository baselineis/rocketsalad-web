#!/usr/bin/env python3
"""Build dist/index.html: inline SVG assets into src/index.template.html.

Markers in the template:
  <!--@sprite-->     hidden <svg> with one <symbol id="sym-NAME"> per non-vehicle asset
  <!--@vehicles-->   one <template id="veh-NAME"> per assets/vehicle-NAME.svg
  /*@symjson*/       JS object {name:[w,h]} of symbol viewBox sizes
  <!--@svg NAME-->   the raw inline <svg> of assets/NAME.svg
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")


def read_svg(path):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"<\?xml.*?\?>", "", s, flags=re.S)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    m = re.search(r"<svg\b([^>]*)>(.*)</svg>", s, flags=re.S)
    if not m:
        raise SystemExit(f"not an svg: {path}")
    attrs, inner = m.group(1), m.group(2)
    vb = re.search(r'viewBox="([^"]+)"', attrs)
    if not vb:
        raise SystemExit(f"no viewBox: {path}")
    return vb.group(1), re.sub(r">\s+<", "><", inner.strip())


def main():
    tpl = open(os.path.join(ROOT, "src", "index.template.html"), encoding="utf-8").read()
    symbols, sizes, vehicles = [], {}, []
    for path in sorted(glob.glob(os.path.join(ASSETS, "*.svg"))):
        name = os.path.splitext(os.path.basename(path))[0]
        vb, inner = read_svg(path)
        if name.startswith("vehicle-"):
            vehicles.append(
                f'<template id="veh-{name[8:]}"><svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" aria-hidden="true">{inner}</svg></template>'
            )
        else:
            x, y, w, h = [float(v) for v in vb.replace(",", " ").split()]
            sizes[name] = [w, h]
            symbols.append(f'<symbol id="sym-{name}" viewBox="{vb}">{inner}</symbol>')

    def inline(m):
        name = m.group(1)
        if not os.path.exists(os.path.join(ASSETS, name + ".svg")):
            print("MISSING asset:", name)
            return ""
        vb, inner = read_svg(os.path.join(ASSETS, name + ".svg"))
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" aria-hidden="true">{inner}</svg>'

    out = tpl
    out = out.replace(
        "<!--@sprite-->",
        '<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true">'
        + "".join(symbols)
        + "</svg>",
    )
    out = out.replace("<!--@vehicles-->", "".join(vehicles))
    out = out.replace("/*@symjson*/", json.dumps(sizes))
    out = re.sub(r"<!--@svg ([\w-]+)-->", inline, out)
    os.makedirs(os.path.join(ROOT, "dist"), exist_ok=True)
    dst = os.path.join(ROOT, "dist", "index.html")
    open(dst, "w", encoding="utf-8").write(out)
    print(f"built {dst}: {len(out.encode())} bytes, {len(symbols)} symbols, {len(vehicles)} vehicles")


if __name__ == "__main__":
    main()
