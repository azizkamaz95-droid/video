#!/usr/bin/env python3
"""Jus de fruits: cuts the photo clips, writes source/shotplan.json, shots.py and plan.json from one shot table."""
import json, os, re, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

EP = os.path.dirname(os.path.abspath(__file__))
IDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"source/ids.json")))
TMP = "/tmp/claude-0/-home-user/scratchpad/jus_crops"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.join(EP, "assets/clips"), exist_ok=True)
os.makedirs(os.path.join(EP, "source"), exist_ok=True)

# (t0, t1, photo key, fx, fy, zoom, [(label, time), ...])   labels are the on-screen words (uppercase)
S = [
    (0.0, 1.54, "cook", .5, .5, "in", [("TU PRÉPARES", 0.29)]),
    (1.54, 2.75, "oil1", .5, .5, "in", [("HUILE D'OLIVE", 2.09)]),
    (2.75, 3.63, "pan", .5, .5, "in", [("DANS TA POÊLE", 3.07)]),
    (3.63, 4.59, "veg", .5, .5, "in", [("SUR TES LÉGUMES", 3.87)]),
    (4.59, 5.73, "salad", .5, .5, "in", [("DANS TA SALADE", 4.83)]),
    (5.73, 7.80, "pour2", .5, .5, "in", [("UN PETIT FILET", 6.52)]),
    (7.80, 10.31, "olive", .5, .5, "in", [("BON POUR LA SANTÉ", 8.85)]),
    (10.31, 12.25, "olives", .5, .5, "in", [("PAS TORT", 10.85)]),
    (12.25, 14.14, "carafe", .5, .5, "in", [("HUILE D'OLIVE", 12.62)]),
    (14.14, 15.37, "carafe2", .5, .5, "in", [("GRAISSES INSATURÉES", 14.14)]),
    (15.37, 18.08, "heart", .5, .5, "in", [("POUR TON CŒUR", 16.23)]),
    (18.08, 19.20, "bowl", .5, .5, "in", [("MAIS ATTENTION", 18.22)]),
    (19.20, 22.01, "oil1", .8, .5, "in", [("SANS LIMITE", 20.65)]),
    (22.01, 23.70, "bottles", .5, .5, "in", [("3 CONSEILS", 22.29)]),
    (23.70, 25.30, "spoon", .5, .5, "in", [("1. UNE CUILLÈRE", 24.90)]),
    (25.30, 27.71, "spoon2", .5, .5, "in", [("DOSER TON HUILE", 25.96)]),
    (27.71, 28.52, "bottle", .5, .5, "in", [("DEPUIS LA BOUTEILLE", 27.87)]),
    (28.52, 31.24, "pour2", .2, .5, "out", [("PAS TROP D'HUILE", 29.48)]),
    (31.24, 32.70, "bottles", .2, .5, "in", [("2. VARIE", 32.12)]),
    (32.70, 35.09, "carafe", .2, .5, "in", [("LES HUILES", 32.70), ("L'HUILE D'OLIVE", 33.80)]),
    (35.09, 35.83, "rape", .5, .5, "in", [("COLZA", 35.49)]),
    (35.83, 36.47, "walnut", .5, .5, "in", [("NOIX", 36.00)]),
    (36.47, 39.02, "omega", .5, .5, "in", [("OMÉGA-3", 37.19)]),
    (39.02, 42.32, "measure", .5, .5, "in", [("3. ATTENTION", 40.47), ("CUMULÉES", 41.42)]),
    (42.32, 43.30, "pan2", .5, .5, "in", [("LA CUISSON", 42.62)]),
    (43.30, 44.16, "salad2", .5, .5, "in", [("L'ASSAISONNEMENT", 43.30)]),
    (44.16, 45.03, "sauce", .5, .5, "in", [("LES SAUCES", 44.30)]),
    (45.03, 48.57, "pasta", .5, .5, "in", [("PLUSIEURS FOIS", 46.55), ("MÊME REPAS", 47.30)]),
    (48.57, 49.75, "bottle", .9, .5, "in", [("RETIENS BIEN", 48.63)]),
    (49.75, 52.08, "avo", .5, .5, "in", [("MATIÈRES GRASSES", 51.31)]),
    (52.08, 53.44, "avo2", .5, .5, "in", [("TON CORPS", 52.24)]),
    (53.44, 55.12, "avo3", .5, .5, "in", [("LES BONNES", 54.16)]),
    (55.12, 56.34, "spoons", .5, .5, "in", [("LES QUANTITÉS", 55.12)]),
    (56.34, 58.26, "olive", .2, .5, "in", [("UN BON ALIMENT", 56.59)]),
    (58.26, 60.21, "spoon", .8, .5, "in", [("LE DOSER", 59.15)]),
    (60.21, 63.51, "salad2", .8, .5, "in", [("ABONNE-TOI", 60.21), ("MIEUX MANGER", 62.48)]),
    (63.51, 64.52, "olives", .8, .5, "out", [("ALLEZ, CIAO !", 63.74)]),
]
OUTRO_T = 64.52
CUT = {"abs": 0.77}  # torse nu : rien sous le nombril
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 68.2, "olives", .5, .5, "out", [])], 1):
        sid = f"s{k}"
        if only and sid not in only:
            continue
        dur = round(t1 - t0 + 0.35, 2)
        n = int(dur * 30)
        if key.startswith("v:"):
            vid, st = key[2:].split("@")
            flt = ("crop=700:1080:760:0,"
                   "scale=1080:1920:flags=lanczos,fps=30,format=yuv420p")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", st, "-t", str(dur), "-i", os.path.join(EP, f"assets/stock/pixabay-video-{vid}.mp4"),
                            "-vf", flt, "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", os.path.join(EP, f"assets/clips/{sid}.mp4")], check=True)
            continue
        im = Image.open(os.path.join(EP, f"assets/stock/pixabay-photo-{IDS[key]}.jpg")).convert("RGB")
        W, H = im.size
        if key in CUT:
            im = im.crop((0, 0, W, int(CUT[key] * H)))
            W, H = im.size
        if key in FACE:
            fx0, fy0, fx1, fy1 = FACE[key]
            box = (int(fx0 * W), int(fy0 * H), int(fx1 * W), int(fy1 * H))
            im.paste(im.crop(box).filter(ImageFilter.GaussianBlur(max(W, H) / 40)), box)
        if W / H > 1.2:
            ww = H * 9 / 16
            bx = min(max(fx * (W - ww), 0), W - ww)
            bg = im.crop((int(bx), 0, int(bx + ww), H)).resize((2160, 3840), Image.LANCZOS).filter(ImageFilter.GaussianBlur(70))
            bg = ImageEnhance.Brightness(bg).enhance(0.55)
            fg = im.resize((2160, int(2160 * H / W)), Image.LANCZOS)
            bg.paste(fg, (0, (3840 - fg.size[1]) // 2))
            bg.save(f"{TMP}/{sid}.jpg", quality=95)
            xz, yz = f"(iw-iw/zoom)*{fx}", f"(ih-ih/zoom)*{fy}"
            zz = ("min(1.0+0.32*on/%d,1.32)" % n) if mode == "in" else ("max(1.32-0.32*on/%d,1.0)" % n)
        else:
            ww = min(W, H * 9 / 16)
            hh = ww * 16 / 9
            if hh > H:
                hh = H
                ww = hh * 9 / 16
            x0 = min(max(fx * (W - ww), 0), W - ww)
            y0 = min(max(fy * (H - hh), 0), H - hh)
            im.crop((int(x0), int(y0), int(x0 + ww), int(y0 + hh))).resize((2160, 3840), Image.LANCZOS).save(f"{TMP}/{sid}.jpg", quality=95)
            xz, yz, zz = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)", zoom(n, mode)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{TMP}/{sid}.jpg", "-vf",
                        f"zoompan=z='{zz}':x='{xz}':y='{yz}':d={n}:s=1080x1920:fps=30", "-t", str(dur),
                        "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", os.path.join(EP, f"assets/clips/{sid}.mp4")], check=True)
    print("clips ok")


def write():
    plan = [[f"s{k}", IDS.get(key, 0), t0, t1, 0] for k, (t0, t1, key, *_r) in enumerate(S, 1)]
    plan.append([f"s{len(S) + 1}", IDS["olives"], OUTRO_T, 68.2, 0])
    json.dump(plan, open(os.path.join(EP, "source/shotplan.json"), "w"))
    lines = []
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        tr = None if k == 1 else TR[(k - 2) % 3]
        lines.append(f'    ("s{k}", {tr!r}, {items!r}),')
    src = open(os.path.join(EP, "../2026-12-07-abdos-dos/shots.py")).read()
    head = src.split("PLAN = [")[0]
    tail = src.split('SHOTS.append(("s25"')[1].split("PUNCH = ")[0]
    ns = len(S) + 1
    tail = 'SHOTS.append(("s%d"' % ns + tail
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "64.52").replace("at(61.50)", "at(64.72)").replace("at(61.85)", "at(65.07)").replace("at(62.11)", "at(65.33)").replace("at(62.80)", "at(66.02)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.29, 1.05), (2.09, 1.05), (3.07, 1.05), (6.52, 1.06), (8.85, 1.05), (12.62, 1.05), (16.23, 1.06), (18.22, 1.07),
         (22.29, 1.08), (24.90, 1.05), (32.12, 1.05), (37.19, 1.06), (40.47, 1.05), (46.55, 1.05), (51.31, 1.06), (64.72, 1.05)]
SHAKE = [18.22, 22.29]
POSES = [(0.20, "curieux"), (4.60, "nutrition"), (8.40, "pouce"), (12.30, "explique"), (18.10, "choc"), (22.05, "trois"), (23.75, "un"),
         (31.30, "deux"), (39.05, "trois"), (48.60, "pointe"), (52.10, "explique"), (56.40, "pouce"), (60.25, "pouce"), (64.60, "app")]
KW = {"huile", "huiles", "olive", "poêle", "légumes", "salade", "santé", "graisses", "insaturées", "cardiovasculaire", "limite", "cuillère", "doser",
      "bouteille", "colza", "noix", "oméga-3", "quantités", "cumulées", "cuisson", "assaisonnement", "sauces", "grasses", "premièrement", "deuxièmement",
      "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "aliment"}
CHAPTERS = [0.0, 23.70, 31.24, 39.02]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#FFC93C"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "HUILE D'OLIVE : SANS LIMITE ?", f"{_a} top: 118px; font-size: 52px;", 0.04, white=True, out=1.3))
_add(13, big("s14", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 22.35, out=23.6))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#FFC93C"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 18.22], ["thump", 22.29], ["check", 39.02], ["notification", 6.52], ["shimmer", 64.72]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 68.2 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Huile olive", "sfx": sfx, "hits": [18.22, 22.29],
              "blocks": [{"type": "myth", "start": 0.0, "end": 15.08}, {"type": "body", "start": 15.08, "end": 59.74}, {"type": "outro", "start": 59.74, "end": 68.23}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
