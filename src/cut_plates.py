import sys, json, base64, io
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

src = sys.argv[1]  # imgs dir
out = sys.argv[2]  # output json
prev = sys.argv[3]  # preview png

# color name -> (semi file prefix, quarter file prefix)
PAIRS = {
    "Lemon":      ("0484b6", "80ad77"),
    "Olive":      ("0a9490", "acefc8"),
    "Cream":      ("1c0c2d", "21aeaa"),
    "Forest":     ("2ce320", "9f59b4"),
    "Sky":        ("5320ad", "6c2922"),
    "Tangerine":  ("54d774", "017d1a"),
    "Aqua":       ("70044c", "695ffb"),
    "Stone":      ("7b2b1b", "84d2ec"),
    "Snow":       ("852807", "78137e"),
    "Amber":      ("8e087c", "be98c5"),
    "Lavender":   ("995748", "1d39a5"),
    "Blush":      ("ccc685", "4db753"),
    "Onyx":       ("ff4cbf", "bbda71"),
}
import glob, os
files = {os.path.basename(f)[7:13]: f for f in glob.glob(src + "/*.jpg")}

def cut(path, size):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    work = im.copy()
    SENT = (255, 0, 255)
    seeds = [(x, 0) for x in range(0, w, 20)] + [(x, h - 1) for x in range(0, w, 20)] + \
            [(0, y) for y in range(0, h, 20)] + [(w - 1, y) for y in range(0, h, 20)]
    for s in seeds:
        if work.getpixel(s) != SENT:
            ImageDraw.floodfill(work, s, SENT, thresh=28)
    a = np.array(work)
    bg = (a[:, :, 0] == 255) & (a[:, :, 1] == 0) & (a[:, :, 2] == 255)
    alpha = np.where(bg, 0, 255).astype(np.uint8)
    am = Image.fromarray(alpha).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.copy(); rgba.putalpha(am)
    ys, xs = np.where(np.array(am) > 128)
    box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    return rgba.crop(box).resize(size, Image.LANCZOS)

res = {}
sheet = Image.new("RGBA", (600, 220 * len(PAIRS)), (230, 225, 215, 255))
for i, (name, (s, q)) in enumerate(PAIRS.items()):
    si = cut(files[s], (400, 200))
    qi = cut(files[q], (200, 200))
    sheet.alpha_composite(si, (10, 220 * i + 10)); sheet.alpha_composite(qi, (420, 220 * i + 10))
    ent = {}
    for k, img in (("semi", si), ("quarter", qi)):
        b = io.BytesIO(); img.save(b, "WEBP", quality=86, method=6)
        ent[k] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
    # average plate color for UI accents
    arr = np.array(qi); m = arr[:, :, 3] > 200
    c = arr[m][:, :3].mean(0).astype(int)
    ent["hex"] = "#%02x%02x%02x" % tuple(c)
    res[name] = ent
json.dump(res, open(out, "w"))
sheet.convert("RGB").resize((300, 110 * len(PAIRS))).save(prev)
print(sum(len(v["semi"]) + len(v["quarter"]) for v in res.values()))
