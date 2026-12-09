#!/usr/bin/env python3
"""Sandwich & sel: cuts the photo clips, writes source/shotplan.json, shots.py and plan.json from one shot table."""
import json, os, re, subprocess, sys
from PIL import Image

EP = os.path.dirname(os.path.abspath(__file__))
IDS = json.load(open("/tmp/sandwich_ids.json"))
TMP = "/tmp/claude-0/-home-user/scratchpad/sandwich_crops"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.join(EP, "assets/clips"), exist_ok=True)
os.makedirs(os.path.join(EP, "source"), exist_ok=True)

# (t0, t1, photo key, fx, fy, zoom, [(label, time), ...])   labels are the on-screen words (uppercase)
S = [
    (0.0, 2.0, "clock", .5, .5, "in", [("IL EST MIDI", 0.19), ("20 MINUTES", 1.46)]),
    (2.0, 3.4, "crowd", .5, .5, "in", [("POUR MANGER", 2.02), ("TU COURS", 2.82)]),
    (3.4, 4.3, "planner", .4, .5, "in", [("DEUX RENDEZ-VOUS", 3.42)]),
    (4.3, 5.8, "tri1", .5, .5, "in", [("UN SANDWICH", 4.75), ("TRIANGLE", 5.39)]),
    (5.8, 7.1, "sup1", .5, .5, "in", [("AU SUPERMARCHÉ", 5.87)]),
    (7.1, 8.8, "cl1", .5, .5, "in", [("PAS IDÉAL ?", 7.64)]),
    (8.8, 10.3, "tri3", .5, .5, "out", [("UN PETIT SANDWICH", 9.24)]),
    (10.3, 11.9, "tri5", .5, .5, "in", [("RIEN DE GRAVE", 10.60)]),
    (11.9, 14.1, "cl2", .5, .5, "in", [("UN DÉTAIL", 12.32), ("JAMAIS VU", 13.41)]),
    (14.1, 16.3, "salt1", .5, .4, "in", [("LE SEL", 15.26)]),
    (16.3, 17.1, "bread", .5, .5, "in", [("LE PAIN", 16.38)]),
    (17.1, 18.1, "cheese", .5, .5, "in", [("LE FROMAGE", 17.26)]),
    (18.1, 19.0, "ham", .5, .5, "in", [("LE JAMBON", 18.22)]),
    (19.0, 19.9, "sauce", .5, .5, "in", [("LES SAUCES", 19.14)]),
    (19.9, 22.2, "sp2", .5, .5, "in", [("ÇA FAIT GRIMPER", 20.31), ("LE SEL", 21.99)]),
    (22.2, 23.5, "tri6", .5, .5, "in", [("DANS TON REPAS", 22.31)]),
    (23.5, 25.6, "salt2", .5, .5, "in", [("LE PIÈGE", 23.76)]),
    (25.6, 26.9, "cl3", .5, .5, "in", [("PAS AU GOÛT", 25.44)]),
    (26.9, 28.5, "scale1", .5, .4, "in", [("UN REPÈRE", 27.48)]),
    (28.5, 30.4, "work", .5, .5, "in", [("MANGER BOUGER", 28.89)]),
    (30.4, 32.6, "cl4", .5, .5, "in", [("1/3 DE SANDWICH", 30.53), ("= 1 G DE SEL", 32.12)]),
    (32.6, 34.2, "sp3", .5, .5, "in", [("POUR UN ADULTE", 33.95)]),
    (34.2, 36.4, "scale2", .5, .5, "in", [("LA LIMITE", 35.04)]),
    (36.4, 38.5, "sp1", .5, .5, "in", [("5 G MAXIMUM", 36.55), ("PAR JOUR", 37.16)]),
    (38.5, 40.0, "pk1", .5, .5, "in", [("LA PROCHAINE FOIS", 39.25)]),
    (40.0, 41.2, "sup3", .5, .5, "in", [("TON DÉJEUNER", 40.29)]),
    (41.2, 42.5, "cl5", .5, .5, "in", [("3 CHOSES", 41.34)]),
    (42.5, 45.9, "sup2", .5, .5, "in", [("1. LIS L'ÉTIQUETTE", 43.54), ("LE SEL", 44.55)]),
    (45.9, 48.8, "two", .5, .5, "in", [("POUR 100 G", 46.07), ("COMPARE 2 SANDWICHS", 47.04)]),
    (48.8, 50.4, "tri4", .5, .5, "in", [("2. ÉVITE", 49.94)]),
    (50.4, 52.1, "tri7", .5, .5, "out", [("SANDWICH TRÈS SALÉ", 50.84)]),
    (52.1, 53.2, "chips", .5, .5, "in", [("+ CHIPS", 52.18)]),
    (53.2, 54.4, "crack", .5, .5, "in", [("+ BISCUITS APÉRO", 53.23)]),
    (54.4, 55.7, "apple2", .5, .5, "in", [("3. AJOUTE", 55.40)]),
    (55.7, 56.5, "apple1", .5, .5, "in", [("UN FRUIT", 55.79)]),
    (56.5, 57.2, "water", .5, .5, "in", [("DE L'EAU", 56.53)]),
    (57.2, 58.3, "cola", .5, .5, "in", [("PAS DE SODA", 57.27)]),
    (58.3, 61.0, "tri2", .5, .5, "in", [("RETIENS BIEN", 58.39), ("PAS BESOIN D'ARRÊTER", 59.88)]),
    (61.0, 63.5, "work", .15, .6, "in", [("TU TRAVAILLES", 61.44), ("PEU DE TEMPS", 62.37)]),
    (63.5, 66.3, "tri1", .3, .5, "out", [("MIEUX LES CHOISIR", 64.89)]),
    (66.3, 70.7, "cl1", .5, .5, "out", [("ABONNE-TOI", 66.40), ("MIEUX MANGER", 67.54), ("JOURNÉE CHARGÉE", 69.03)]),
]
OUTRO_T = 70.70
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 74.2, "tri3", .5, .5, "out", [])], 1):
        sid = f"s{k}"
        if only and sid not in only:
            continue
        dur = round(t1 - t0 + 0.35, 2)
        n = int(dur * 30)
        im = Image.open(os.path.join(EP, f"assets/stock/pixabay-photo-{IDS[key]}.jpg")).convert("RGB")
        W, H = im.size
        ww = min(W, H * 9 / 16)
        hh = ww * 16 / 9
        if hh > H:
            hh = H
            ww = hh * 9 / 16
        x0 = min(max(fx * (W - ww), 0), W - ww)
        y0 = min(max(fy * (H - hh), 0), H - hh)
        im.crop((int(x0), int(y0), int(x0 + ww), int(y0 + hh))).resize((2160, 3840), Image.LANCZOS).save(f"{TMP}/{sid}.jpg", quality=95)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", f"{TMP}/{sid}.jpg", "-vf",
                        f"zoompan=z='{zoom(n, mode)}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=30", "-t", str(dur),
                        "-an", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", os.path.join(EP, f"assets/clips/{sid}.mp4")], check=True)
    print("clips ok")


def write():
    plan = [[f"s{k}", IDS[key], t0, t1, 0] for k, (t0, t1, key, *_r) in enumerate(S, 1)]
    plan.append([f"s{len(S) + 1}", IDS["tri3"], OUTRO_T, 74.2, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "70.70").replace("at(61.50)", "at(70.90)").replace("at(61.85)", "at(71.25)").replace("at(62.11)", "at(71.51)").replace("at(62.80)", "at(72.20)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.19, 1.05), (2.02, 1.05), (5.87, 1.05), (15.26, 1.09), (21.99, 1.07), (23.76, 1.06), (32.19, 1.07), (36.76, 1.08),
         (41.53, 1.06), (47.52, 1.06), (53.23, 1.05), (57.27, 1.06), (66.40, 1.05), (70.96, 1.05)]
SHAKE = [15.26, 23.76]
POSES = [(0.20, "fatigue"), (4.35, "curieux"), (7.15, "sceptique"), (11.95, "choc"), (14.15, "pointe"), (23.55, "non"),
         (26.95, "explique"), (30.45, "nutrition"), (36.45, "pointe"), (38.55, "explique"), (41.25, "trois"), (42.55, "un"),
         (48.85, "deux"), (54.45, "trois"), (58.35, "pouce"), (63.55, "explique"), (66.35, "pouce"), (70.75, "app")]
KW = {"midi", "minutes", "sandwich", "sandwichs", "supermarché", "sel", "piège", "gramme", "grammes", "cinq", "trois", "étiquette",
      "chips", "fruit", "eau", "soda", "abonne-toi", "manger", "salé", "calibodi", "calibodicom", "calibodi.com", "détail", "repère"}
CHAPTERS = [0.0, 42.54, 48.88, 54.50]
'''
    open(os.path.join(EP, "shots.py"), "w").write(head + plan_txt + tail + post)
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "LE PIÈGE DU SANDWICH", f"{_a} top: 118px; font-size: 58px;", 0.04, white=True, out=1.9))
_add(9, big("s10", "sel", "SEL", f"{_a} top: 1250px; font-size: 330px; color: {A}; {SH}", 15.30, out=16.2))
_add(23, big("s24", "cinq", "5 g", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 36.60, out=38.4))
_add(20, big("s21", "un", "1 g", f"{_a} top: 1250px; font-size: 260px; color: {A}; {SH}", 32.15, out=32.6))
_add(26, big("s27", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 41.55, out=42.5))
_add(19, sources("s20", "Manger Bouger", 28.9))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh)
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 15.26], ["thump", 23.76], ["check", 36.60], ["notification", 12.32], ["shimmer", 70.90]]
    sfx = [s for s in sfx if not (70.5 <= s[1] <= 73.6 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Sandwich et sel", "sfx": sfx, "hits": [15.26, 23.76],
              "blocks": [{"type": "myth", "start": 0.0, "end": 41.2}, {"type": "body", "start": 41.2, "end": 70.7}, {"type": "outro", "start": 70.7, "end": 74.13}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
