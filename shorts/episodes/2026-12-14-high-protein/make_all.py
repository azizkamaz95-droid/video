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
    (0.0, 1.22, "cart", .5, .5, "in", [("TES COURSES", 0.58)]),
    (1.22, 2.66, "yog", .5, .5, "in", [("LES YAOURTS", 1.89)]),
    (2.66, 3.54, "dess", .5, .5, "in", [("LES DESSERTS", 2.82)]),
    (3.54, 4.44, "bar", .5, .5, "in", [("BARRES PROTÉINÉES", 3.54)]),
    (4.44, 5.74, "yog2", .5, .5, "in", [("TU CHOISIS", 4.58)]),
    (5.74, 7.05, "protein", .5, .5, "in", [("« HIGH PROTEIN »", 5.74)]),
    (7.05, 8.51, "cart2", .5, .5, "in", [("SUR L'EMBALLAGE", 7.05)]),
    (8.51, 10.11, "plate", .5, .5, "in", [("FORCÉMENT MEILLEUR", 9.15)]),
    (10.11, 11.01, "salad", .5, .5, "in", [("TA SANTÉ", 10.36)]),
    (11.01, 12.44, "mus1", .5, .5, "in", [("TES MUSCLES", 11.35)]),
    (12.44, 13.58, "protein", .2, .5, "out", [("MAIS ATTENTION", 12.66)]),
    (13.58, 14.88, "bars2", .5, .5, "in", [("RICHE EN PROTÉINES", 14.04)]),
    (14.88, 17.57, "plate", .8, .5, "in", [("PAS ÉQUILIBRÉ", 15.20)]),
    (17.57, 20.21, "cart3", .5, .5, "in", [("3 CHOSES À VÉRIFIER", 17.89)]),
    (20.21, 22.46, "scale", .5, .5, "in", [("1. REGARDE", 20.89)]),
    (22.46, 23.5, "scale", .9, .5, "in", [("POUR 100 G", 22.46)]),
    (23.5, 27.35, "bars3", .5, .5, "in", [("PAS LES GROS CHIFFRES", 25.18)]),
    (27.35, 28.95, "note", .5, .5, "in", [("2. REGARDE", 28.47)]),
    (28.95, 29.99, "sugar", .5, .5, "in", [("LES SUCRES", 28.95)]),
    (29.99, 30.91, "butter", .5, .5, "in", [("GRAS SATURÉS", 29.99)]),
    (30.91, 32.0, "note", .9, .5, "in", [("TABLEAU NUTRITIONNEL", 30.91)]),
    (32.0, 34.96, "yogA", .5, .5, "in", [("COMPARE", 32.0), ("VERSION CLASSIQUE", 33.12)]),
    (34.96, 36.58, "list", .5, .5, "in", [("3. LA LISTE", 36.02)]),
    (36.58, 40.09, "ingr", .5, .5, "in", [("INGRÉDIENTS", 36.58), ("ORDRE DÉCROISSANT", 38.49)]),
    (40.09, 43.32, "ingr", .2, .5, "out", [("CE QUI COMPOSE", 41.14), ("TON PRODUIT", 42.02)]),
    (43.32, 46.35, "egg", .5, .5, "in", [("RAPPELLE-TOI", 43.70), ("LES ŒUFS", 45.72)]),
    (46.35, 47.15, "salmon", .5, .5, "in", [("LE POISSON", 46.51)]),
    (47.15, 48.19, "lent", .5, .5, "in", [("LENTILLES", 47.23)]),
    (48.19, 49.07, "chick", .5, .5, "in", [("POIS CHICHES", 48.51)]),
    (49.07, 50.92, "dairy", .5, .5, "in", [("LAITIERS NATURE", 49.51)]),
    (50.92, 53.8, "bars3", .85, .5, "out", [("PAS BESOIN", 51.35), ("ÉTIQUETTE SPORTIVE", 52.86)]),
    (53.8, 55.18, "plate", .3, .5, "in", [("BIEN MANGER", 53.96)]),
    (55.18, 57.02, "list2", .5, .5, "in", [("APPRENDS À LIRE", 55.57)]),
    (57.02, 59.76, "cart2", .8, .5, "in", [("CE QU'ON TE PROMET", 57.50), ("SUR L'EMBALLAGE", 58.37)]),
    (59.76, 62.32, "salad", .2, .5, "in", [("ABONNE-TOI", 59.76), ("MIEUX MANGER", 60.90)]),
    (62.32, 64.63, "yogA", .8, .5, "out", [("BONS CHOIX", 62.08), ("ALLEZ, CIAO !", 63.60)]),
]
OUTRO_T = 64.63
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 68.2, "dairy", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["dairy"], OUTRO_T, 68.2, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "64.63").replace("at(61.50)", "at(64.83)").replace("at(61.85)", "at(65.18)").replace("at(62.11)", "at(65.44)").replace("at(62.80)", "at(66.13)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.58, 1.05), (1.89, 1.05), (3.54, 1.05), (5.74, 1.08), (9.15, 1.05), (11.35, 1.06), (14.04, 1.05), (17.89, 1.08),
         (20.89, 1.05), (22.46, 1.06), (28.47, 1.05), (32.0, 1.05), (36.02, 1.05), (43.70, 1.06), (51.35, 1.05), (64.83, 1.05)]
SHAKE = [5.74, 17.89]
POSES = [(0.20, "curieux"), (4.50, "choc"), (8.55, "sceptique"), (12.50, "non"), (14.90, "pointe"), (17.60, "trois"), (20.25, "un"),
         (27.40, "deux"), (34.98, "trois"), (43.35, "nutrition"), (50.95, "explique"), (55.20, "pouce"), (59.80, "pouce"), (64.70, "app")]
KW = {"protein", "protéines", "protéinées", "yaourts", "desserts", "barres", "emballage", "équilibré", "grammes", "chiffres", "sucres", "gras", "saturés",
      "tableau", "ingrédients", "œufs", "poisson", "lentilles", "pois", "chiches", "laitiers", "étiquette", "premièrement", "deuxièmement", "troisièmement",
      "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "promet", "muscles"}
CHAPTERS = [0.0, 20.21, 27.35, 34.96]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#B6F23B"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "« HIGH PROTEIN » : UN PIÈGE ?", f"{_a} top: 118px; font-size: 52px;", 0.04, white=True, out=1.2))
_add(13, big("s14", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 17.9, out=19.4))
_add(15, big("s16", "cent", "100 g", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 22.5, out=23.4))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#B6F23B"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 5.74], ["thump", 17.89], ["check", 34.96], ["notification", 12.66], ["shimmer", 64.83]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 68.2 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "High protein", "sfx": sfx, "hits": [5.74, 17.89],
              "blocks": [{"type": "myth", "start": 0.0, "end": 15.08}, {"type": "body", "start": 15.08, "end": 59.74}, {"type": "outro", "start": 59.74, "end": 68.23}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
