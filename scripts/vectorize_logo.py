"""Trace docs/assets/brand/logo-print.png into logo-filled.svg and logo-outline.svg.

Run from docs/assets/brand. Needs Pillow and potrace.
"""
import re, subprocess
from PIL import Image, ImageFilter
src = Image.open("logo-print.png").convert("RGB")
if src.size != (1000, 1000):
    src = src.resize((1000, 1000), Image.Resampling.LANCZOS); src.save("logo-print.png", optimize=True)
paper = src.getpixel((20, 20))
big = src.resize((4000, 4000), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(6))
mask = big.point(lambda v: v).convert("RGB")
px = mask.load(); out = Image.new("1", mask.size, 1); o = out.load()
for y in range(4000):
    for x in range(4000):
        r, g, b = px[x, y]
        if abs(r - paper[0]) + abs(g - paper[1]) + abs(b - paper[2]) > 150: o[x, y] = 0
# Widen the gaps to the favicon spec (about 48 px at 1024): move the parts apart, open the nib slit.
from PIL import ImageDraw, ImageChops
ink = ImageChops.invert(out.convert("L"))
def part(seed):
    work = ink.copy(); ImageDraw.floodfill(work, (seed[0]*4, seed[1]*4), 128)
    return work.point(lambda v: 255 if v == 128 else 0)
def moved(img, dx, dy): return ImageChops.offset(img, round(dx*4), round(dy*4))
cap, bottle, holder, nib = part((420, 380)), part((400, 650)), part((640, 600)), part((760, 300))
cut = ImageDraw.Draw(nib)
cut.line([(708*4, 324*4), (743*4, 170*4)], fill=0, width=26*4)
cut.ellipse([(708-23)*4, (324-23)*4, (708+23)*4, (324+23)*4], fill=0)
ax, ay = 0.233, -0.972
total = moved(cap, 0, -28)
for layer in (bottle, moved(holder, 30, 0), moved(nib, 30 + 34*ax, 34*ay)): total = ImageChops.lighter(total, layer)
ImageChops.invert(total).convert("1").save("mask.pbm")
subprocess.run(["potrace", "mask.pbm", "-b", "svg", "-o", "trace.svg", "-t", "400", "-a", "1.2", "-O", "0.6"], check=True)
t = open("trace.svg").read()
sx, sy = map(float, re.search(r"scale\(([-\d.]+),([-\d.]+)\)", t).groups())
ty = float(re.search(r"translate\([-\d.]+,([-\d.]+)\)", t).group(1))
k = 1000 / 4000
def conv(d):
    toks = re.findall(r"[a-zA-Z]|-?\d+\.?\d*", d); i = 0; cur = (0, 0); start = (0, 0); cmd = None; res = []
    def P(x, y): return f"{x*sx*k:.1f} {(y*sy+ty)*k:.1f}"
    while i < len(toks):
        if toks[i].isalpha():
            cmd = toks[i]; i += 1
            if cmd in "zZ": res.append("Z"); cur = start
            continue
        n = {"m": 2, "M": 2, "l": 2, "L": 2, "c": 6, "C": 6}[cmd]
        v = list(map(float, toks[i:i+n])); i += n
        pts = [(v[j], v[j+1]) for j in range(0, n, 2)]
        if cmd.islower(): pts = [(cur[0]+x, cur[1]+y) for x, y in pts]
        cur = pts[-1]
        if cmd in "mM": start = cur; res.append("M " + P(*cur)); cmd = "l" if cmd == "m" else "L"
        elif cmd in "lL": res.append("L " + P(*cur))
        else: res.append("C " + " ".join(P(*p) for p in pts))
    return " ".join(res)
d = " ".join(conv(m) for m in re.findall(r'<path d="([^"]+)"', t))
head = '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">\n'
open("logo-filled.svg", "w").write(head + f'  <title>Niltavi Obsidian Theme</title>\n  <path fill="#000" fill-rule="evenodd" d="{d}"/>\n</svg>\n')
open("logo-outline.svg", "w").write(head + f'  <title>Niltavi Obsidian Theme · Outline</title>\n  <defs><clipPath id="silhouette"><path clip-rule="evenodd" d="{d}"/></clipPath></defs>\n  <g clip-path="url(#silhouette)" fill="none" stroke="#000" stroke-linecap="round" stroke-linejoin="round"><path stroke-width="54" d="{d}"/></g>\n</svg>\n')
print(len(d), d.count("M"))
