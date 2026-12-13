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
    (0.0, 1.14, "bot1", .5, .5, "in", [("LE MATIN", 0.53)]),
    (1.14, 2.02, "glassb", .5, .5, "in", [("BOUTEILLE PLEINE", 1.14)]),
    (2.02, 2.76, "work", .5, .5, "in", [("TU TRAVAILLES", 2.10)]),
    (2.76, 3.86, "meet", .5, .5, "in", [("RENDEZ-VOUS", 3.17)]),
    (3.86, 4.91, "run", .5, .5, "in", [("TU COURS", 4.02)]),
    (4.91, 5.95, "alarm", .5, .5, "in", [("17 HEURES", 5.02)]),
    (5.95, 8.37, "bot2", .5, .5, "in", [("PRESQUE PAS TOUCHÉ", 6.84)]),
    (8.37, 9.95, "dr1", .5, .5, "in", [("BOIRAS PLUS", 9.15)]),
    (9.95, 11.08, "sunset", .5, .5, "in", [("CE SOIR", 10.04)]),
    (11.08, 12.12, "deskA", .5, .5, "in", [("LE PROBLÈME", 11.27)]),
    (12.12, 13.71, "glass1", .5, .5, "in", [("OUBLIÉ", 12.94)]),
    (13.71, 15.08, "glass2", .5, .5, "in", [("L'HYDRATATION", 13.71)]),
    (15.08, 17.57, "splash", .5, .5, "in", [("3 ASTUCES", 15.89)]),
    (17.57, 19.43, "ice", .5, .5, "in", [("1. L'EAU", 18.45)]),
    (19.43, 21.75, "habit", .5, .5, "in", [("TES HABITUDES", 20.15)]),
    (21.75, 23.11, "wake", .5, .5, "in", [("AU RÉVEIL", 22.14)]),
    (23.11, 25.12, "work", .15, .5, "out", [("DÉBUT DE JOURNÉE", 23.45)]),
    (25.12, 26.87, "meal", .5, .5, "in", [("CHAQUE REPAS", 25.62)]),
    (26.87, 29.28, "bot1", .1, .5, "in", [("2. TA BOUTEILLE", 27.99)]),
    (29.28, 30.16, "desk2", .5, .5, "in", [("CHAMP DE VISION", 29.28)]),
    (30.16, 31.76, "bag", .5, .5, "in", [("DANS TON SAC", 30.96)]),
    (31.76, 33.76, "old", .5, .5, "in", [("UN TIROIR ?", 31.76), ("OUBLIÉE", 33.76)]),
    (33.76, 36.82, "glass3", .5, .5, "in", [("3. RÉGULIER", 36.10)]),
    (36.82, 38.43, "dr2", .5, .5, "in", [("PETITES QUANTITÉS", 37.06)]),
    (38.43, 40.37, "dr3", .5, .5, "in", [("SANS ATTENDRE", 38.68), ("LA SOIF", 39.47)]),
    (40.37, 42.54, "lab2", .05, .5, "in", [("TES URINES", 41.73)]),
    (42.54, 45.99, "lab2", .5, .5, "in", [("JAUNE PÂLE", 43.00), ("BON REPÈRE", 44.21)]),
    (45.99, 47.1, "bot1", .9, .5, "in", [("RETIENS BIEN", 46.05)]),
    (47.1, 49.27, "dr1", .8, .5, "out", [("PAS 1 LITRE", 48.38), ("D'UN COUP", 48.86)]),
    (49.27, 51.67, "sunset", .2, .5, "in", [("LE SOIR", 49.42), ("COMPENSER", 49.99)]),
    (51.67, 54.35, "alarm", .3, .5, "in", [("LA RÉGULARITÉ", 52.80)]),
    (54.35, 58.31, "glass1", .8, .5, "in", [("ABONNE-TOI", 54.35), ("TON CORPS", 56.36)]),
    (58.31, 59.74, "bot2", .2, .5, "out", [("ALLEZ, CIAO !", 58.70)]),
]
OUTRO_T = 59.74
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 63.4, "glass1", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["glass1"], OUTRO_T, 63.4, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "59.74").replace("at(61.50)", "at(59.94)").replace("at(61.85)", "at(60.29)").replace("at(62.11)", "at(60.55)").replace("at(62.80)", "at(61.24)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.53, 1.05), (3.17, 1.05), (5.02, 1.07), (6.84, 1.05), (10.04, 1.06), (13.71, 1.05), (15.89, 1.08), (18.45, 1.06),
         (22.14, 1.05), (27.99, 1.06), (36.10, 1.05), (41.73, 1.06), (43.00, 1.06), (48.38, 1.07), (52.80, 1.05), (59.94, 1.05)]
SHAKE = [5.02, 15.89]
POSES = [(0.20, "fatigue"), (2.05, "curieux"), (4.95, "choc"), (8.40, "sceptique"), (11.10, "pointe"), (15.10, "trois"), (18.50, "un"),
         (26.90, "deux"), (34.80, "trois"), (40.40, "nutrition"), (46.00, "explique"), (51.70, "pouce"), (54.40, "pouce"), (59.80, "app")]
KW = {"bouteille", "eau", "pleine", "heures", "soir", "hydratation", "astuces", "verre", "réveil", "repas", "sac", "tiroir", "soif", "urines", "jaune",
      "pâle", "litre", "régularité", "premièrement", "deuxièmement", "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "habitudes", "corps"}
CHAPTERS = [0.0, 18.45, 26.87, 33.76]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#FF3D81"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "TU BOIS ASSEZ D'EAU ?", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.0))
_add(12, big("s13", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 15.9, out=17.4))
_add(5, big("s6", "dix", "17 h", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 5.05, out=5.9))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#FF3D81"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 5.02], ["thump", 15.89], ["check", 33.76], ["notification", 12.94], ["shimmer", 59.94]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 63.4 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Hydratation", "sfx": sfx, "hits": [5.02, 15.89],
              "blocks": [{"type": "myth", "start": 0.0, "end": 15.08}, {"type": "body", "start": 15.08, "end": 59.74}, {"type": "outro", "start": 59.74, "end": 63.43}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
