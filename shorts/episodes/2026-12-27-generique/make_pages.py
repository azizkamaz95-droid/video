import numpy as np, os, random
from PIL import Image, ImageFilter, ImageDraw, ImageChops
L = "/home/user/video/shorts/format-viral/personnage"
PW, PH = 1024, 1560
FULL = "v7-h-pose v7-h-mur v7-h-transfo v7-h-soleil-dos v7-sp-planete v7-sp-barre v7-sp-comete v7-sp-trounoir v7-w-foret v7-w-volcan v7-w-sommet v7-w-orage v7-y-power v11-m2-course v14-n1-vtaper v14-n1-gains v14-n1-ressort v7-h-pompe".split()
CLOSE = "v7-h-colere v7-sp-lune v7-sp-soleil v7-w-desert v7-w-cascade v7-y-double v7-e-joie v7-e-rage v15-m-bras v15-m-pecs v15-m-dos v15-m-abdos v15-m-epaules v15-o-feu v15-o-or v15-o-reflet v15-f-lignes v15-f-flash v14-n2-rival v14-n2-reaction v14-n1-biceps".split()
TA = [[(.04, .03), (.57, .03), (.51, .34), (.04, .34)], [(.59, .03), (.96, .03), (.96, .34), (.53, .34)], [(.13, .27), (.87, .27), (.91, .60), (.09, .60)],
      [(.04, .54), (.53, .54), (.47, .97), (.04, .97)], [(.57, .54), (.96, .54), (.96, .97), (.51, .97)]]
TB = [[(.04, .03), (.96, .03), (.96, .28), (.04, .34)], [(.04, .30), (.40, .30), (.35, .64), (.04, .64)], [(.34, .34), (.68, .34), (.64, .72), (.30, .66)],
      [(.62, .30), (.96, .30), (.96, .64), (.58, .64)], [(.04, .68), (.96, .62), (.96, .97), (.04, .97)]]
TC = [[(.04, .03), (.64, .03), (.50, .40), (.04, .40)], [(.68, .03), (.96, .03), (.96, .40), (.56, .40)], [(.04, .36), (.50, .36), (.58, .70), (.04, .70)],
      [(.46, .36), (.96, .36), (.96, .72), (.54, .72)], [(.04, .66), (.96, .66), (.96, .97), (.04, .97)]]
TPL = [TA, TB, TC]
rs = np.random.RandomState(5)
rnd = random.Random(8)
recent = []


def pick(aspect):
    pool = CLOSE if aspect > 1.15 else FULL
    for _ in range(40):
        n = rnd.choice(pool)
        if n not in recent[-10:]:
            recent.append(n)
            return n
    return rnd.choice(pool)


def page(tpl, mirror, side):
    S = 2
    pg = Image.new("RGB", (PW, PH), (240, 229, 200))
    for poly in tpl:
        pts = [((1 - x) if mirror else x, y) for x, y in poly]
        P = [(x * PW, y * PH) for x, y in pts]
        xs, ys = [p[0] for p in P], [p[1] for p in P]
        bw, bh = int(max(xs) - min(xs)), int(max(ys) - min(ys))
        m = Image.new("L", (PW * S, PH * S), 0)
        ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in P], fill=255)
        m = m.resize((PW, PH), Image.LANCZOS)
        # ombre portée sur ce qui est dessous
        sh = m.filter(ImageFilter.GaussianBlur(12))
        sh = ImageChops.offset(sh, 8, 14).point(lambda v: int(v * .55))
        pg.paste((0, 0, 0), (0, 0), sh)
        pg.paste((252, 250, 244), (0, 0), m)               # liseré blanc
        inner = m.filter(ImageFilter.MinFilter(13))
        name = pick(bw / max(bh, 1))
        im = Image.open(f"{L}/{name}.png").convert("RGB")
        w, h = im.size
        tw, th = bw, bh
        sc = max(tw / w, th / h)
        im = im.resize((int(w * sc) + 1, int(h * sc) + 1), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 110, 2))
        x0 = (im.width - tw) // 2
        y0 = (im.height - th) // 2
        art = Image.new("RGB", (PW, PH), (0, 0, 0))
        art.paste(im.crop((x0, y0, x0 + tw, y0 + th)), (int(min(xs)), int(min(ys))))
        pg.paste(art, (0, 0), inner)
    a = np.asarray(pg).astype(np.float32) + rs.normal(0, 4, (PH, PW, 1))
    g = np.clip(1 - np.arange(PW) / 230.0, 0, 1) ** 1.6 * 0.55
    if side == "l":
        g = g[::-1]
    a *= (1 - g)[None, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


K = 14
os.makedirs("assets/pages", exist_ok=True)
for i in range(K + 1):
    page(TPL[i % 3], (i // 3) % 2 == 1, "r").save(f"assets/pages/r{i}.png")
for i in range(K + 1):
    page(TPL[(i + 1) % 3], (i // 2) % 2 == 0, "l").save(f"assets/pages/b{i}.png")
print("ok")
