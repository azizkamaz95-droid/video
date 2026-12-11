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
    (0.0, 2.0, "home", .5, .5, "in", [("CHEZ TOI", 0.37)]),
    (2.0, 3.48, "studio1", 1.0, .5, "in", [("REPRENDRE LE SPORT", 1.81)]),
    (3.48, 5.0, "v:30418@8", .5, .5, "in", [("AU SOL", 3.48), ("DES POMPES", 4.26)]),
    (5.0, 7.31, "v:30418@0", .5, .5, "in", [("IMPOSSIBLE", 5.56), ("DE REMONTER", 6.20)]),
    (7.31, 8.75, "beach", .5, .5, "in", [("DEUXIÈME ESSAI", 7.74)]),
    (8.75, 10.03, "studio2", 1.0, .5, "in", [("TROISIÈME ESSAI", 8.99)]),
    (10.03, 11.49, "grass", 1.0, .6, "in", [("RIEN À FAIRE", 10.19)]),
    (11.49, 14.36, "burp", 1.0, .5, "in", [("PAS ASSEZ DE FORCE", 12.91)]),
    (14.36, 16.4, "ledge", .3, .5, "out", [("MAIS ATTENDS", 14.42)]),
    (16.4, 18.52, "v:30418@14", .5, .5, "in", [("PAS DIRECT AU SOL", 16.47)]),
    (18.52, 20.93, "white", .5, .5, "in", [("3 ÉTAPES", 18.84)]),
    (20.93, 22.77, "brick", .5, .5, "in", [("1. CONTRE UN MUR", 21.41)]),
    (22.77, 24.93, "ledge", .45, .7, "in", [("MAINS À HAUTEUR", 23.04), ("DE POITRINE", 23.97)]),
    (24.93, 28.7, "ledge", .0, .5, "in", [("PIEDS EN ARRIÈRE", 25.33), ("CORPS ALIGNÉ", 27.42)]),
    (28.7, 31.1, "ledge", .8, .6, "out", [("2. SUPPORT STABLE", 29.58)]),
    (31.1, 32.87, "kitchen", .5, .5, "in", [("PLAN DE TRAVAIL", 31.34)]),
    (32.87, 34.07, "studio2", .6, .5, "in", [("SUPPORT BAS", 33.11)]),
    (34.07, 36.23, "gym", .95, .5, "in", [("PLUS DIFFICILE", 34.71)]),
    (36.23, 38.7, "burp", .85, .5, "out", [("3. MAÎTRISE", 37.60)]),
    (38.7, 40.24, "v:30418@18", .5, .5, "in", [("POMPES AU SOL", 39.20)]),
    (40.24, 42.24, "v:30418@4", .5, .5, "in", [("RÉPÉTITIONS PROPRES", 41.07)]),
    (42.24, 44.26, "beach", .85, .5, "in", [("PAS 20 D'UN COUP", 43.05)]),
    (44.26, 45.21, "ledge", .6, .5, "in", [("ET SURTOUT", 44.28)]),
    (45.21, 46.89, "gym", .9, .6, "in", [("NE BRÛLE PAS", 45.37), ("LES ÉTAPES", 45.87)]),
    (46.89, 48.27, "v:30418@11", .5, .5, "in", [("ADAPTE LA DIFFICULTÉ", 47.15)]),
    (48.27, 50.9, "grass", 1.0, .6, "out", [("TON NIVEAU", 48.45), ("TA FORCE", 49.78)]),
    (50.9, 52.58, "beach", .15, .5, "in", [("RETIENS BIEN", 50.90)]),
    (52.58, 54.77, "ledge", .15, .5, "in", [("PAS FORCÉMENT AU SOL", 53.17)]),
    (54.77, 56.92, "v:30418@21", .5, .5, "in", [("ABONNE-TOI", 54.77), ("PROGRESSE", 55.39)]),
    (56.92, 59.24, "home", .8, .5, "out", [("DE ZÉRO", 57.41), ("ALLEZ, CIAO !", 58.38)]),
]
OUTRO_T = 59.24
FACE = {"studio1": (.05, .45, .20, .80), "studio2": (.15, .30, .32, .65), "burp": (.0, .45, .17, .80), "grass": (.63, .30, 1.0, .67),
        "ledge": (.64, .50, .82, .88), "gym": (.36, .08, .54, .38)}
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 63.0, "empty", .5, .5, "out", [])], 1):
        sid = f"s{k}"
        if only and sid not in only:
            continue
        dur = round(t1 - t0 + 0.35, 2)
        n = int(dur * 30)
        if key.startswith("v:"):
            vid, st = key[2:].split("@")
            flt = ("crop=608:1080:900:0,split[a][b];[b]crop=278:540:330:130,boxblur=30:3[bb];[a][bb]overlay=330:130,"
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
    plan.append([f"s{len(S) + 1}", IDS["empty"], OUTRO_T, 63.0, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "59.24").replace("at(61.50)", "at(59.44)").replace("at(61.85)", "at(59.79)").replace("at(62.11)", "at(60.05)").replace("at(62.80)", "at(60.74)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.18, 1.05), (3.48, 1.06), (5.56, 1.08), (10.19, 1.06), (12.91, 1.06), (14.42, 1.05), (18.84, 1.08), (21.41, 1.06),
         (25.33, 1.05), (31.34, 1.06), (37.60, 1.06), (43.05, 1.07), (47.15, 1.05), (50.90, 1.06), (54.77, 1.05), (59.44, 1.05)]
SHAKE = [5.56, 18.84]
POSES = [(0.20, "fatigue"), (3.50, "curieux"), (5.50, "choc"), (7.35, "non"), (11.50, "sceptique"), (14.40, "pointe"), (18.55, "trois"),
         (20.95, "un"), (28.75, "deux"), (36.25, "trois"), (44.30, "explique"), (50.95, "pointe"), (54.80, "pouce"), (57.00, "pouce"), (59.30, "app")]
KW = {"pompes", "pompe", "mur", "sol", "force", "étapes", "support", "niveau", "difficile", "difficulté", "vingt", "zéro", "trois", "premièrement",
      "deuxièmement", "troisièmement", "poitrine", "aligné", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "impossible", "remonter"}
CHAPTERS = [0.0, 20.93, 28.7, 36.23]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#FF6B35"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "POMPES : TU BLOQUES ?", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.9))
_add(10, big("s11", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 18.85, out=20.4))
_add(21, big("s22", "vg", "20", f"{_a} top: 1250px; font-size: 330px; color: {A}; {SH}", 43.07, out=44.2))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#FF6B35"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 5.56], ["thump", 18.84], ["check", 36.23], ["notification", 10.19], ["shimmer", 59.44]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 63.0 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Pompes progression", "sfx": sfx, "hits": [5.56, 18.84],
              "blocks": [{"type": "myth", "start": 0.0, "end": 18.52}, {"type": "body", "start": 18.52, "end": 59.24}, {"type": "outro", "start": 59.24, "end": 62.93}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
