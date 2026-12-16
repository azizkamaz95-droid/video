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
    (0.0, 1.07, "phone1", .5, .5, "in", [("TU OUVRES TIKTOK", 0.58)]),
    (1.07, 1.80, "phone3", .5, .5, "in", [("OU INSTAGRAM", 1.07)]),
    (1.80, 2.83, "phone4", .5, .5, "in", [("QUELQU'UN", 2.42)]),
    (2.83, 4.35, "scale", .5, .5, "in", [("PERDU 15 KILOS", 3.39)]),
    (4.35, 6.05, "abs", .5, .5, "in", [("DES ABDOS", 5.01)]),
    (6.05, 8.06, "lift", .5, .5, "in", [("DISCIPLINE INCROYABLE", 6.20)]),
    (8.06, 9.57, "alone", .5, .5, "in", [("ET TOI", 8.12)]),
    (9.57, 10.55, "mirror", .5, .5, "in", [("TON REFLET", 9.73)]),
    (10.55, 13.58, "alone3", .5, .5, "in", [("POURQUOI", 11.25), ("PAS AUSSI VITE", 12.31)]),
    (13.58, 15.11, "win", .5, .5, "in", [("TU OUBLIES", 14.32)]),
    (15.11, 17.21, "cal", .5, .5, "in", [("TES JOURNÉES ENTIÈRES", 15.91)]),
    (17.21, 20.34, "phone2", .5, .5, "in", [("MEILLEURS MOMENTS", 17.68), ("PUBLIÉS", 19.12)]),
    (20.34, 22.01, "scale2", .5, .5, "in", [("CETTE COMPARAISON", 20.57)]),
    (22.01, 24.76, "mirror", .2, .5, "out", [("FAUSSE TA PERCEPTION", 22.49)]),
    (24.76, 26.67, "list", .5, .5, "in", [("3 CHOSES", 25.22)]),
    (26.67, 29.72, "phone1", .8, .5, "in", [("1. FAIS LE TRI", 27.71), ("TES COMPTES", 28.51)]),
    (29.72, 33.97, "phone3", .8, .5, "in", [("PAS À LA HAUTEUR", 32.93)]),
    (33.97, 35.98, "phone2", .2, .5, "in", [("MASQUE-LES", 33.97), ("DÉSABONNE-TOI", 34.62)]),
    (35.98, 38.32, "scale", .9, .5, "in", [("2. ARRÊTE", 36.80), ("DE MESURER", 37.22)]),
    (38.32, 40.27, "abs", .2, .5, "in", [("PHYSIQUE DES AUTRES", 39.03)]),
    (40.27, 43.85, "cal3", .5, .5, "in", [("AUJOURD'HUI", 41.70), ("IL Y A UN MOIS", 42.58)]),
    (43.85, 46.35, "list", .8, .5, "in", [("3. PETITES VICTOIRES", 45.13)]),
    (46.35, 47.56, "work", .5, .5, "in", [("SÉANCE TERMINÉE", 46.50)]),
    (47.56, 49.32, "lift", .85, .5, "in", [("EXERCICE MAÎTRISÉ", 48.18)]),
    (49.32, 51.99, "cal2", .5, .5, "in", [("HABITUDE TENUE", 50.29)]),
    (51.99, 54.76, "beach", .5, .5, "in", [("RAPPELLE-TOI", 52.0), ("PAS LE MÊME RÉSULTAT", 53.99)]),
    (54.76, 57.41, "runb", .5, .5, "in", [("FIER DE TON PARCOURS", 56.05)]),
    (57.41, 59.27, "nb", .5, .5, "in", [("TA SEULE COMPARAISON", 57.97)]),
    (59.27, 61.36, "cal3", .8, .5, "in", [("LA PERSONNE D'HIER", 60.16)]),
    (61.36, 64.97, "run", .5, .5, "in", [("TON RYTHME", 62.59), ("SANS TE COMPARER", 63.59)]),
    (64.97, 66.06, "beach", .8, .5, "out", [("ALLEZ, CIAO !", 65.19)]),
]
OUTRO_T = 66.06
CUT = {"abs": 0.77}  # torse nu : rien sous le nombril
FACE = {}  # règle du 2026-12-11 : l'utilisateur ne veut PLUS de visages floutés
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 69.7, "run", .5, .5, "out", [])], 1):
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
    plan.append([f"s{len(S) + 1}", IDS["run"], OUTRO_T, 69.7, 0])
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
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "66.06").replace("at(61.50)", "at(66.26)").replace("at(61.85)", "at(66.61)").replace("at(62.11)", "at(66.87)").replace("at(62.80)", "at(67.56)")
    plan_txt = ("PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]\n")
    # accents on a few shots: hook, SEL, 1 g, 5 g, 3
    hook = ('SHOTS[0] = SHOTS[0][:5] + acc(lab("s1", "hook", "LE PIÈGE DU SANDWICH", "left: 0; width: 1080px; text-align: center; top: 118px; font-size: 62px;", 0.04, white=True, out=1.9))\n'
            'SHOTS[0] = SHOTS[0][:5] + (SHOTS[0][5] + _h1, SHOTS[0][6] + _c1, SHOTS[0][7] + _j1)\n') if False else ""
    post = '''PUNCH = [(0.58, 1.06), (2.42, 1.05), (3.39, 1.06), (5.01, 1.07), (6.20, 1.05), (8.12, 1.05), (11.25, 1.05), (14.32, 1.06),
         (17.68, 1.06), (22.49, 1.06), (25.22, 1.08), (27.71, 1.05), (36.80, 1.05), (45.13, 1.06), (57.97, 1.06), (66.26, 1.05)]
SHAKE = [5.01, 25.22]
POSES = [(0.20, "curieux"), (4.40, "choc"), (8.10, "sceptique"), (13.60, "pointe"), (15.15, "explique"), (20.40, "non"), (24.80, "trois"),
         (26.70, "un"), (36.00, "deux"), (43.90, "trois"), (51.99, "pouce"), (57.45, "explique"), (61.40, "pouce"), (66.20, "app")]
KW = {"tiktok", "instagram", "kilos", "abdos", "discipline", "reflet", "compares", "comparaison", "perception", "progrès", "comptes", "désabonne-toi",
      "masque-les", "physique", "victoires", "séance", "habitude", "fier", "parcours", "hier", "rythme", "premièrement", "deuxièmement", "troisièmement",
      "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "autres"}
CHAPTERS = [0.0, 26.67, 35.98, 43.85]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#FF4D4D"))
    # accents are patched in by hand below (hook + big numbers)
    sh = open(os.path.join(EP, "shots.py")).read()
    extra = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "ARRÊTE DE TE COMPARER", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.0))
_add(14, big("s15", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 25.25, out=26.5))
_add(3, big("s4", "kg", "15 kg", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 3.4, out=4.3))
'''
    sh = sh.replace("PUNCH = [", extra + "\nPUNCH = [", 1)
    open(os.path.join(EP, "shots.py"), "w").write(sh.replace("#FFC93C", "#FF4D4D"))
    print("shots ok")
    # sound plan
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 5.01], ["thump", 25.22], ["check", 43.85], ["notification", 1.07], ["shimmer", 66.26]]
    sfx = [s for s in sfx if not (59.0 <= s[1] <= 69.7 and s[0] != "shimmer")]
    sfx.sort(key=lambda a: a[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Comparaison", "sfx": sfx, "hits": [5.01, 25.22],
              "blocks": [{"type": "myth", "start": 0.0, "end": 15.08}, {"type": "body", "start": 15.08, "end": 59.74}, {"type": "outro", "start": 59.74, "end": 69.73}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
