import numpy as np, os
from PIL import Image, ImageFilter
L = "/home/user/video/shorts/format-viral/personnage"
PW, PH, B = 1024, 1560, 24
R = ["v7-h-colere", "v7-sp-comete", "v11-m2-course", "v7-h-mur", "v7-w-volcan", "v7-sp-planete", "v7-w-orage", "v7-h-pompe", "v7-h-pose"]
BK = ["v7-sp-soleil", "v7-w-sommet", "v7-sp-barre", "v7-h-soleil-dos", "v7-w-cascade", "v7-sp-trounoir", "v7-w-desert", "v7-h-transfo"]
rs = np.random.RandomState(3)


def mk(name, side, out):
    im = Image.open(f"{L}/{name}.png").convert("RGB")
    w, h = im.size
    cw = int(h * 512 / 780)
    x0 = (w - cw) // 2
    im = im.crop((x0, 0, x0 + cw, h)).resize((PW - 2 * B, PH - 2 * B), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 120, 2))
    pg = Image.new("RGB", (PW, PH), (238, 226, 194))
    pg.paste(im, (B, B))
    a = np.asarray(pg).astype(np.float32)
    a += rs.normal(0, 5, (PH, PW, 1))
    g = np.clip(1 - np.arange(PW) / 240.0, 0, 1) ** 1.6 * 0.6
    if side == "l":
        g = g[::-1]
    a *= (1 - g)[None, :, None]
    e = np.minimum(np.minimum(np.arange(PH)[:, None], PH - 1 - np.arange(PH)[:, None]), 60) / 60.0
    a *= (0.82 + 0.18 * e)[:, :, None] if False else 1
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out)


for i, n in enumerate(R):
    mk(n, "r", f"assets/pages/r{i}.png")
for i, n in enumerate(BK):
    mk(n, "l", f"assets/pages/b{i + 1}.png")
mk("v7-h-soleil-dos", "l", "assets/pages/b0.png")
# bruit de pellicule
g = Image.fromarray(np.where(rs.rand(256, 256) > .5, 255, 0).astype(np.uint8)).convert("RGBA")
al = (rs.rand(256, 256) * 70).astype(np.uint8)
g.putalpha(Image.fromarray(al))
g.save("assets/pages/grain.png")
print("pages ok", len(os.listdir("assets/pages")))
