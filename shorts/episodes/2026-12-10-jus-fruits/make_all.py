#!/usr/bin/env python3
"""Jus de fruits: cuts the photo clips, writes source/shotplan.json, shots.py and plan.json from one shot table."""
import json, os, re, subprocess, sys
from PIL import Image

EP = os.path.dirname(os.path.abspath(__file__))
IDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"source/ids.json")))
TMP = "/tmp/claude-0/-home-user/scratchpad/jus_crops"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.join(EP, "assets/clips"), exist_ok=True)
os.makedirs(os.path.join(EP, "source"), exist_ok=True)

# (t0, t1, photo key, fx, fy, zoom, [(label, time), ...])   labels are the on-screen words (uppercase)
S = [
    (0.0, 1.4, "man", .5, .5, "in", [("IMAGINE", 0.19)]),
    (1.4, 2.35, "feet", .5, .5, "in", [("AU TRAVAIL", 1.48)]),
    (2.35, 4.27, "bf", .5, .5, "in", [("PETIT-DÉJEUNER", 2.83), ("EXPRESS", 3.39)]),
    (4.27, 5.24, "clock", .5, .5, "in", [("À 10 H", 4.51)]),
    (5.24, 6.3, "sup", .5, .5, "in", [("SUPERMARCHÉ", 5.72)]),
    (6.3, 7.26, "bak", .5, .5, "in", [("OU BOULANGERIE", 6.60)]),
    (7.26, 8.07, "oj", .5, .5, "in", [("JUS D'ORANGE", 7.41)]),
    (8.07, 9.4, "tea", .5, .5, "in", [("THÉ GLACÉ", 8.29)]),
    (9.4, 10.55, "oj2", .5, .5, "out", [("C'EST MIEUX", 10.17)]),
    (10.55, 11.66, "cola", .5, .5, "in", [("QU'UN SODA", 10.62)]),
    (11.66, 12.9, "pour1", .5, .5, "in", [("MAIS ATTENTION", 11.81)]),
    (12.9, 14.4, "pour2", .5, .5, "in", [("PEUT-ÊTRE UNE ERREUR", 12.95)]),
    (14.4, 15.9, "smo3", .3, .5, "in", [("JUS DE FRUITS", 14.80), ("100 %", 15.28)]),
    (15.9, 17.0, "squeeze", .5, .5, "in", [("PUR JUS", 15.92)]),
    (17.0, 17.77, "sug1", .5, .5, "in", [("SANS SUCRE AJOUTÉ", 17.00)]),
    (17.77, 19.39, "sug4", .5, .5, "in", [("SUCRES LIBRES", 18.33)]),
    (19.39, 21.24, "or7", .5, .5, "in", [("UN FRUIT ENTIER", 20.12)]),
    (21.24, 22.69, "oat", .5, .5, "in", [("TRÈS PEU", 21.71), ("DE FIBRES", 22.19)]),
    (22.69, 24.14, "sm2", .5, .5, "in", [("RASSASIE MOINS", 22.70)]),
    (24.14, 26.13, "or2", .5, .5, "in", [("3 ASTUCES", 24.36)]),
    (26.13, 27.65, "wl1", .5, .5, "in", [("1. REMPLACE", 26.13)]),
    (27.65, 29.4, "cola2", .5, .5, "in", [("BOISSONS SUCRÉES", 28.45)]),
    (29.4, 30.45, "pit5", .5, .5, "in", [("PAR DE L'EAU", 29.40)]),
    (30.45, 31.92, "wl2", .5, .5, "in", [("RONDELLES DE CITRON", 31.06)]),
    (31.92, 33.27, "mint", .5, .5, "in", [("OU DE LA MENTHE", 32.04)]),
    (33.27, 35.36, "ber", .5, .5, "in", [("2. FRUITS", 33.27), ("ENVIE DE FRUITS", 34.49)]),
    (35.36, 36.66, "ap", .5, .5, "in", [("UNE POMME", 36.08)]),
    (36.66, 37.54, "or8", .5, .5, "in", [("UNE ORANGE", 36.82)]),
    (37.54, 38.57, "ban", .5, .5, "in", [("UNE BANANE ENTIÈRE", 37.69)]),
    (38.57, 40.42, "pour3", .5, .5, "in", [("PAS UN GRAND VERRE", 38.89), ("DE JUS", 39.61)]),
    (40.42, 41.96, "shelf", .5, .5, "in", [("3. REGARDE", 40.42)]),
    (41.96, 43.4, "shelf2", .5, .5, "in", [("LES ÉTIQUETTES", 41.96)]),
    (43.4, 44.17, "sug6", .5, .5, "in", [("COMPARE LES SUCRES", 43.47)]),
    (44.17, 45.5, "meas", .5, .5, "in", [("POUR 100 ML", 44.17)]),
    (45.5, 46.44, "tea4", .5, .5, "in", [("THÉS GLACÉS", 45.72)]),
    (46.44, 47.27, "jb", .5, .5, "in", [("NECTARS", 46.55)]),
    (47.27, 48.78, "smo4", .5, .5, "in", [("BOISSONS AUX FRUITS", 47.40)]),
    (48.78, 49.81, "smw", .5, .5, "in", [("RETIENS BIEN", 48.85)]),
    (49.81, 51.8, "smo1", .5, .5, "in", [("BOIRE DES FRUITS", 50.05)]),
    (51.8, 53.74, "smo5", .5, .5, "in", [("PAS FORCÉMENT", 52.54)]),
    (53.74, 54.87, "sug5", .5, .5, "in", [("PEU SUCRÉ ?", 53.90)]),
    (54.87, 56.16, "wl7", .5, .5, "in", [("PRENDS SOIN", 55.06), ("DE TOI", 55.44)]),
    (56.16, 58.44, "br6", .5, .5, "in", [("PETITS CHOIX", 56.57), ("DU QUOTIDIEN", 57.21)]),
    (58.44, 60.0, "ap8", .5, .5, "in", [("ABONNE-TOI", 58.44), ("CONSEILS SIMPLES", 59.23)]),
    (60.0, 61.9, "pit3", .5, .5, "in", [("CHANGE TES HABITUDES", 60.95)]),
    (61.9, 63.01, "bf2", .5, .5, "out", [("ALLEZ, CIAO !", 62.14)]),
]
OUTRO_T = 63.01
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 66.7, "pit5", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["pit5"], OUTRO_T, 66.7, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "63.01").replace("at(61.50)", "at(63.21)").replace("at(61.85)", "at(63.56)").replace("at(62.11)", "at(63.82)").replace("at(62.80)", "at(64.51)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.19, 1.05), (4.51, 1.06), (7.41, 1.05), (10.62, 1.07), (14.80, 1.06), (15.30, 1.09), (18.33, 1.07), (22.19, 1.06),
         (24.36, 1.06), (26.13, 1.05), (33.27, 1.05), (40.42, 1.05), (44.17, 1.06), (48.85, 1.06), (58.44, 1.05), (63.21, 1.05)]
SHAKE = [15.30, 24.68]
POSES = [(0.20, "fatigue"), (4.30, "curieux"), (7.30, "pointe"), (9.45, "sceptique"), (11.70, "choc"), (14.45, "explique"),
         (17.80, "non"), (19.40, "pointe"), (24.15, "trois"), (26.15, "un"), (33.30, "deux"), (40.45, "trois"), (43.40, "nutrition"),
         (48.80, "explique"), (54.90, "pouce"), (58.45, "pointe"), (62.00, "pouce"), (63.05, "app")]
KW = {"jus", "orange", "soda", "sucre", "sucres", "libres", "fruit", "fruits", "fibres", "eau", "citron", "menthe", "pomme", "banane",
      "étiquettes", "millilitres", "nectars", "glacé", "glacés", "erreur", "trois", "astuces", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "thé", "100"}
CHAPTERS = [0.0, 26.13, 33.27, 40.42]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#35C7FF"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "LE PIÈGE DU JUS DE FRUITS", f"{_a} top: 118px; font-size: 54px;", 0.04, white=True, out=1.3))
_add(12, big("s13", "cent", "100 %", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 15.30, out=15.9))
_add(19, big("s20", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 24.68, out=26.0))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#35C7FF"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 15.30], ["thump", 24.68], ["check", 40.42], ["notification", 12.95], ["shimmer", 63.21]]
    sfx = [s for s in sfx if not (63.0 <= s[1] <= 66.0 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Jus de fruits", "sfx": sfx, "hits": [15.30, 24.68],
              "blocks": [{"type": "myth", "start": 0.0, "end": 24.14}, {"type": "body", "start": 24.14, "end": 63.01}, {"type": "outro", "start": 63.01, "end": 66.62}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
