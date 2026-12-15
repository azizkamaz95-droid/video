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
    (0.0, 1.30, "gym1", .5, .5, "in", [("REPRENDRE LE SPORT", 0.77)]),
    (1.30, 2.83, "sched", .5, .5, "in", [("TES SÉANCES", 2.46)]),
    (2.83, 3.81, "cal", .5, .5, "in", [("RÉGULIÈREMENT", 2.83)]),
    (3.81, 5.08, "cal4", .5, .5, "in", [("PUIS UN JOUR", 4.05)]),
    (5.08, 6.28, "tired", .5, .5, "in", [("FATIGUÉ", 5.08)]),
    (6.28, 7.18, "busy", .5, .5, "in", [("CHOSES À FAIRE", 6.28)]),
    (7.18, 9.33, "sofa", .5, .5, "in", [("PAS DE SÉANCE", 8.13)]),
    (9.33, 11.42, "guilt", .5, .5, "in", [("TU CULPABILISES", 10.13)]),
    (11.42, 13.35, "papers", .5, .5, "in", [("PERDRE TES PROGRÈS", 12.22)]),
    (13.35, 14.89, "think", .5, .5, "in", [("PAS ASSEZ MOTIVÉ", 13.76)]),
    (14.89, 16.72, "stress", .5, .5, "in", [("PAS LE TEMPS", 15.35)]),
    (16.72, 19.53, "wrong", .5, .5, "in", [("FAUSSE ROUTE", 18.16)]),
    (19.53, 21.62, "cal2", .5, .5, "in", [("3 CHOSES", 19.85)]),
    (21.62, 24.35, "back1", .5, .5, "in", [("1. TES MUSCLES", 22.34)]),
    (24.35, 27.74, "sleep", .5, .5, "in", [("BESOIN DE TEMPS", 26.11), ("RÉCUPÉRER", 27.0)]),
    (27.74, 29.49, "back2", .5, .5, "in", [("S'ADAPTER", 27.75)]),
    (29.49, 31.43, "couch", .5, .5, "in", [("2. REPOS", 31.01)]),
    (31.43, 32.70, "lying", .5, .5, "in", [("PAS IMMOBILITÉ", 31.43)]),
    (32.70, 34.64, "sofa", .8, .5, "out", [("TU TE SENS BIEN", 33.74)]),
    (34.64, 35.5, "walk", .5, .5, "in", [("UNE PETITE MARCHE", 35.10)]),
    (35.5, 37.67, "stretch", .5, .5, "in", [("MOUVEMENTS DOUX", 35.78)]),
    (37.67, 39.76, "sched", .8, .5, "in", [("3. ORGANISE", 38.73)]),
    (39.76, 42.40, "cal4", .8, .5, "in", [("À L'AVANCE", 39.77), ("JOURS SANS", 40.56)]),
    (42.40, 45.53, "back2", .2, .5, "in", [("MÊMES MUSCLES", 44.65)]),
    (45.53, 47.70, "gym2", .5, .5, "in", [("RETIENS BIEN", 46.53)]),
    (47.70, 50.90, "plan", .5, .5, "in", [("MANQUER UNE SÉANCE", 48.18), ("PAS TON OBJECTIF", 49.94)]),
    (50.90, 52.83, "cal", .8, .5, "in", [("LA RÉGULARITÉ", 51.63)]),
    (52.83, 54.60, "dumb", .5, .5, "in", [("PAS TOUS LES JOURS", 53.63)]),
    (54.60, 58.23, "walk", .2, .5, "out", [("SUR LA DURÉE", 55.88), ("SANS ÉPUISER", 56.54)]),
    (58.23, 60.23, "gym1", .8, .5, "in", [("ABONNE-TOI", 58.23), ("PROGRESSE", 58.86)]),
    (60.23, 62.71, "stretch2", .5, .5, "out", [("SANS TE DÉTRUIRE", 60.55), ("ALLEZ, CIAO !", 62.04)]),
]
OUTRO_T = 62.71
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 66.4, "gym1", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["gym1"], OUTRO_T, 66.4, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "62.71").replace("at(61.50)", "at(62.91)").replace("at(61.85)", "at(63.26)").replace("at(62.11)", "at(63.52)").replace("at(62.80)", "at(64.21)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.77, 1.05), (2.46, 1.05), (5.08, 1.06), (8.13, 1.06), (10.13, 1.07), (12.22, 1.05), (18.16, 1.08), (19.85, 1.07),
         (22.34, 1.05), (27.0, 1.05), (31.01, 1.05), (35.10, 1.05), (38.73, 1.05), (46.53, 1.06), (51.63, 1.05), (62.91, 1.05)]
SHAKE = [10.13, 19.85]
POSES = [(0.20, "curieux"), (5.00, "fatigue"), (9.35, "choc"), (13.40, "sceptique"), (16.75, "non"), (19.55, "trois"), (21.65, "un"),
         (29.55, "deux"), (37.70, "trois"), (45.60, "explique"), (50.95, "pointe"), (54.65, "pouce"), (58.30, "pouce"), (62.75, "app")]
KW = {"sport", "séances", "séance", "fatigué", "culpabilises", "progrès", "motivé", "fausse", "route", "muscles", "récupérer", "adapter", "repos", "immobilité",
      "marche", "mouvements", "renforcement", "musculaire", "régularité", "objectif", "durée", "épuiser", "détruire", "premièrement", "deuxièmement",
      "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "entraînement", "entraîner"}
CHAPTERS = [0.0, 21.62, 29.49, 37.67]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#9B6BFF"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "SÉANCE MANQUÉE : TU CULPABILISES ?", f"{_a} top: 118px; font-size: 46px;", 0.04, white=True, out=1.3))
_add(12, big("s13", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 19.9, out=21.4))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#9B6BFF"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 10.13], ["thump", 19.85], ["check", 37.67], ["notification", 6.28], ["shimmer", 62.91]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 66.4 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Repos et seance", "sfx": sfx, "hits": [10.13, 19.85],
              "blocks": [{"type": "myth", "start": 0.0, "end": 15.08}, {"type": "body", "start": 15.08, "end": 59.74}, {"type": "outro", "start": 59.74, "end": 66.43}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
