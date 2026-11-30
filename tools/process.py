#!/usr/bin/env python3
"""Připraví fotky pro web z originálů: EXIF otočení, srovnání, ořez (3:2 / 2:3), zmenšení.
Použití: python3 tools/process.py <adresar_originalu> <vystupni_adresar_webu>"""
import sys, os, json
from PIL import Image, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
EXCLUDE = {"IMG_8868.jpg", "IMG_8914.jpg", "IMG_8929.jpg"}  # duplicity + vyřazené
ROTATE = {"IMG_8934.jpg": 21}                        # stupně proti směru hodinových ručiček
# ořez: (x0, y0, šířka) jako podíl šířky obrázku; výška se dopočítá podle poměru stran
CROP = {
    "IMG_8865.jpg": (0.0, 0.0, 0.86),   # pryč hlava na pravém okraji
    "IMG_8936.jpg": (0.15, 0.0, 0.85),  # pryč obličej na levém okraji
}
FULL, MEDIUM, THUMB = 2000, 1280, 800

def max_crop_after_rotate(w, h, deg):
    import math
    a = math.radians(abs(deg)); c, s = math.cos(a), math.sin(a)
    k = min(w / (w * c + h * s), h / (w * s + h * c))
    return int(w * k), int(h * k)

os.makedirs(f"{OUT}/img/full", exist_ok=True); os.makedirs(f"{OUT}/img/thumb", exist_ok=True); os.makedirs(f"{OUT}/img/medium", exist_ok=True)
meta = []
for f in sorted(os.listdir(SRC)):
    if not f.lower().endswith(".jpg") or f in EXCLUDE: continue
    im = Image.open(os.path.join(SRC, f))
    taken = im.getexif().get(306, "")
    im = ImageOps.exif_transpose(im).convert("RGB")
    w, h = im.size
    if f in ROTATE:
        cw, ch = max_crop_after_rotate(w, h, ROTATE[f])
        im = im.rotate(ROTATE[f], resample=Image.BICUBIC, expand=True)
        W, H = im.size
        im = im.crop(((W - cw) // 2, (H - ch) // 2, (W + cw) // 2, (H + ch) // 2))
        w, h = im.size
    if f in CROP:
        x0, y0, fw = CROP[f]
        cw = int(w * fw); ch = int(cw * h / w)
        x, y = int(w * x0), int(h * y0)
        im = im.crop((x, y, x + cw, y + ch))
    name = f.lower()
    for size, d, q in ((FULL, "full", 84), (MEDIUM, "medium", 82), (THUMB, "thumb", 78)):
        c = im.copy(); c.thumbnail((size, size), Image.LANCZOS)
        c.save(f"{OUT}/img/{d}/{name}", quality=q, optimize=True, progressive=True)
    t = Image.open(f"{OUT}/img/thumb/{name}")
    meta.append({"file": name, "w": t.size[0], "h": t.size[1], "taken": taken})
    print(f, im.size)
with open(f"{OUT}/photos.js", "w") as fh:
    fh.write("window.PHOTOS = " + json.dumps(meta, indent=1) + ";\n")
