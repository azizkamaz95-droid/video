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
    (0.0, 1.04, "clock", .5, .5, "in", [("IL EST MIDI", 0.37)]),
    (1.04, 2.68, "typing", .5, .5, "in", [("PLEIN DE CHOSES", 1.30)]),
    (2.68, 4.84, "lunchbox", .5, .5, "in", [("VITE À MANGER", 3.09)]),
    (4.84, 7.69, "laptop", .5, .5, "in", [("RETOUR À L'ORDI", 5.01)]),
    (7.69, 9.97, "phone", .5, .5, "in", [("TU MANGES", 7.74), ("TES MESSAGES", 9.23)]),
    (9.97, 11.25, "mailenv", .5, .5, "in", [("TES MAILS", 10.43)]),
    (11.25, 13.64, "planner", .5, .5, "in", [("LA SUITE", 12.03)]),
    (13.64, 15.9, "plate2", .5, .5, "in", [("TON DÉJEUNER", 15.16)]),
    (15.9, 17.48, "plate", .5, .5, "out", [("ÉQUILIBRÉ ?", 16.22)]),
    (17.48, 19.7, "clockB", .5, .5, "in", [("3 ASTUCES", 17.72)]),
    (19.7, 21.57, "sand", .5, .5, "in", [("MANQUE DE TEMPS", 20.37)]),
    (21.57, 24.69, "salmon", .5, .5, "in", [("1. ASSOCIE", 21.57), ("DES PROTÉINES", 23.73)]),
    (24.69, 26.22, "veg", .5, .5, "in", [("DES LÉGUMES", 24.85), ("DES FÉCULENTS", 25.33)]),
    (26.22, 28.06, "rice", .5, .5, "in", [("DU RIZ", 27.34)]),
    (28.06, 28.95, "egg", .5, .5, "in", [("DES ŒUFS", 28.32)]),
    (28.95, 30.23, "veg2", .5, .5, "in", [("LÉGUMES CUITS", 29.11)]),
    (30.23, 32.88, "eggveg", .5, .5, "in", [("RAPIDE", 30.95), ("COMPLET", 31.74)]),
    (32.88, 35.47, "prep1", .5, .5, "in", [("2. PRÉPARE", 33.84), ("PORTION EN PLUS", 34.33)]),
    (35.47, 38.9, "prep2", .5, .5, "in", [("AU DÎNER", 35.53), ("POUR LE LENDEMAIN", 37.30)]),
    (38.9, 42.91, "clock", .15, .5, "out", [("TU GAGNES DU TEMPS", 39.46), ("PLUS DE CHOIX", 40.99)]),
    (42.91, 46.87, "park", .5, .5, "in", [("3. UNE PAUSE", 44.36)]),
    (46.87, 50.24, "lunch3", .5, .5, "in", [("LOIN DE L'ÉCRAN", 47.44), ("PRENDS LE TEMPS", 48.86)]),
    (50.24, 52.15, "salad", .5, .5, "in", [("RETIENS BIEN", 50.33)]),
    (52.15, 54.09, "wok", .5, .5, "in", [("PAS FORCÉMENT", 52.74), ("CUISINER 1 H", 53.35)]),
    (54.09, 56.9, "salade2", .5, .5, "in", [("PETITES HABITUDES", 55.60)]),
    (56.9, 59.07, "plate", .3, .5, "in", [("LA DIFFÉRENCE", 57.45)]),
    (59.07, 61.7, "plate2", .8, .5, "in", [("ABONNE-TOI", 59.07), ("CONSEILS SIMPLES", 60.34)]),
    (61.7, 63.33, "veg", .8, .5, "in", [("TA SANTÉ", 61.95)]),
    (63.33, 64.58, "veg2", .3, .5, "out", [("ALLEZ, CIAO !", 63.71)]),
]
OUTRO_T = 64.58
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 68.0, "salad", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["salad"], OUTRO_T, 68.0, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "64.58").replace("at(61.50)", "at(64.78)").replace("at(61.85)", "at(65.13)").replace("at(62.11)", "at(65.39)").replace("at(62.80)", "at(66.08)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.37, 1.05), (3.09, 1.05), (5.01, 1.05), (7.74, 1.05), (12.03, 1.05), (15.16, 1.06), (17.72, 1.08), (21.57, 1.06),
         (27.34, 1.06), (28.32, 1.06), (33.84, 1.05), (39.46, 1.05), (44.36, 1.06), (50.33, 1.06), (59.07, 1.05), (64.78, 1.05)]
SHAKE = [17.72, 28.32]
POSES = [(0.20, "fatigue"), (2.70, "curieux"), (7.70, "choc"), (13.65, "sceptique"), (17.50, "trois"), (21.60, "un"), (26.25, "nutrition"),
         (32.90, "deux"), (38.95, "explique"), (42.95, "trois"), (50.25, "pointe"), (54.10, "pouce"), (59.10, "pouce"), (64.60, "app")]
KW = {"midi", "ordinateur", "messages", "mails", "déjeuner", "équilibré", "astuces", "protéines", "légumes", "féculents", "riz", "œufs",
      "dîner", "lendemain", "pause", "écran", "manger", "habitudes", "premièrement", "deuxièmement", "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "temps"}
CHAPTERS = [0.0, 21.57, 32.88, 42.91]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#3DE0C0"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "TON DÉJEUNER EST-IL ÉQUILIBRÉ ?", f"{_a} top: 118px; font-size: 50px;", 0.04, white=True, out=1.0))
_add(9, big("s10", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 17.75, out=19.4))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#3DE0C0"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 17.72], ["thump", 28.32], ["check", 42.91], ["notification", 10.43], ["shimmer", 64.78]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 68.0 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Dejeuner equilibre", "sfx": sfx, "hits": [17.72, 28.32],
              "blocks": [{"type": "myth", "start": 0.0, "end": 17.48}, {"type": "body", "start": 17.48, "end": 64.58}, {"type": "outro", "start": 64.58, "end": 68.17}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
