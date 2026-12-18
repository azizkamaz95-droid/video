#!/usr/bin/env python3
"""Jus de fruits: cuts the photo clips, writes source/shotplan.json, shots.py and plan.json from one shot table."""
import json, os, re, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

EP = os.path.dirname(os.path.abspath(__file__))
IDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"source/ids.json")))
TMP = "/tmp/claude-0/-home-user/scratchpad/abdos100_crops"
os.makedirs(TMP, exist_ok=True)
os.makedirs(os.path.join(EP, "assets/clips"), exist_ok=True)
os.makedirs(os.path.join(EP, "source"), exist_ok=True)

# (t0, t1, photo key, fx, fy, zoom, [(label, time), ...])   labels are the on-screen words (uppercase)
S = [
    (0.0, 1.94, "abs1", .5, .5, "in", []),
    (1.94, 4.92, "abs3", .5, .5, "in", [("TES ABDOS", 2.27), ("PAS PLUS GROS ?", 3.30)]),
    (4.92, 6.42, "band", .5, .5, "in", [("POURQUOI ?", 5.38)]),
    (6.42, 9.95, "mg:muscles", .5, .5, "in", []),
    (9.95, 16.84, "mg:progress", .5, .5, "in", []),
    (16.84, 22.62, "mg:reps", .5, .5, "in", []),
    (22.62, 29.18, "mg:split", .5, .5, "in", []),
    (29.18, 35.11, "mg:torso1", .5, .5, "in", []),
    (35.11, 39.45, "mg:torso2", .5, .5, "in", []),
    (39.45, 46.01, "plank2", .5, .5, "in", [("STABILISATION", 40.80), ("CONTRE LE MOUVEMENT", 42.59), ("BASSIN · COLONNE", 44.24)]),
    (46.01, 48.01, "hang", .5, .5, "in", [("3 CHANGEMENTS", 46.57)]),
    (48.01, 53.30, "wheel", .5, .5, "in", [("1. SÉRIES DURES", 48.97), ("CONTRÔLÉES", 52.02)]),
    (53.30, 58.11, "hang2", .5, .5, "in", [("2. + DE RÉSISTANCE", 54.12), ("VARIANTE PLUS DURE", 56.34)]),
    (58.11, 60.91, "crunch", .5, .5, "in", [("3. PAS QUE", 58.11), ("LE GAINAGE", 59.65)]),
    (60.91, 63.80, "plank", .5, .5, "in", [("FLEXION", 61.23), ("ROTATION", 61.88), ("STABILISATION", 62.39)]),
    (63.80, 66.70, "mg:mg500", .5, .5, "in", []),
    (66.70, 69.33, "mg:stimulus", .5, .5, "in", []),
    (69.33, 71.76, "abs2", .5, .5, "in", [("COMME LES AUTRES", 69.48), ("MUSCLES", 70.54)]),
    (71.76, 75.89, "leg", .5, .5, "in", [("ABONNE-TOI", 71.76), ("TON CORPS", 74.39)]),
]
OUTRO_T = 75.89
CUT = {"abs1": 0.66, "abs2": 0.62, "abs3": 0.60, "abs4": 0.75, "band": 0.8, "hang": 0.78}
FACE = {}
TR = ["whip", "zoom", "flash"]


def zoom(n, mode):
    return ("min(1.0+0.14*on/%d,1.14)" % n) if mode == "in" else ("max(1.14-0.14*on/%d,1.0)" % n)


def cut():
    only = set(sys.argv[2:])
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S + [(OUTRO_T, 80.2, "abs4", .5, .5, "out", [])], 1):
        sid = f"s{k}"
        if only and sid not in only:
            continue
        if key.startswith("mg:"):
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
    plan.append([f"s{len(S) + 1}", IDS["abs4"], OUTRO_T, 80.2, 0])
    json.dump(plan, open(os.path.join(EP, "source/shotplan.json"), "w"))
    lines = []
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        tr = None if k == 1 else TR[(k - 2) % 3]
        lines.append(f'    ("s{k}", {tr!r}, {key!r}, {items!r}),')
    src = open(os.path.join(EP, "../2026-12-07-abdos-dos/shots.py")).read()
    head = src.split("PLAN = [")[0]
    tail = src.split('SHOTS.append(("s25"')[1].split("PUNCH = ")[0]
    ns = len(S) + 1
    tail = 'SHOTS.append(("s%d"' % ns + tail
    tail = tail.replace("s25", f"s{ns}").replace("61.30", "75.89").replace("at(61.50)", "at(76.09)").replace("at(61.85)", "at(76.44)").replace("at(62.11)", "at(76.70)").replace("at(62.80)", "at(77.39)")
    plan_txt = ("exec(open(os.path.join(EP, 'mg.py')).read())\n"
                "PLAN = [\n" + "\n".join(lines) + "\n]\n"
                "import json as _j\n_S = _j.load(open(os.path.join(EP, \"source/shotplan.json\")))\n"
                f"BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:{len(S)}]\n"
                "SHOTS = []\n"
                "for (sid, tr, key, items), (a, b) in zip(PLAN, BOUNDS):\n"
                "    if key.startswith('mg:'):\n"
                "        SHOTS.append((sid, 'mg', a, b, tr, *MGS[key[3:]](sid, a, b)))\n"
                "    else:\n"
                "        SHOTS.append((sid, sid, a, b, tr, *mk(sid, items, b)))\n")
    post = '''
def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_cnt = ('<div class="big" id="s1-n">0</div>', "#s1-n { left: 0; width: 1080px; text-align: center; top: 190px; font-size: 460px; color: #35C7FF; text-shadow: 0 20px 70px rgba(0,0,0,.7); }",
        'const _c1={v:0};tl.fromTo("#s1-n",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.25,ease:"power4.out"},at(0.42));'
        'tl.to(_c1,{v:100,duration:.7,ease:"power2.out",onUpdate:()=>{document.getElementById("s1-n").textContent=Math.round(_c1.v);}},at(0.45));')
_add(0, _cnt, lab("s1", "hook", "ABDOS PAR JOUR", "left: 0; width: 1080px; text-align: center; top: 700px; font-size: 90px;", 0.75, white=True))
_add(10, big("s11", "tr", "3", f"{C} top: 360px; font-size: 520px; color: {A}; {SH}", 46.33, out=47.9))
PUNCH = [(0.45, 1.07), (2.27, 1.05), (3.30, 1.06), (6.68, 1.05), (10.69, 1.05), (17.40, 1.06), (21.25, 1.07), (24.37, 1.05), (29.90, 1.05),
         (35.44, 1.05), (40.80, 1.06), (46.33, 1.08), (48.97, 1.05), (54.12, 1.05), (61.23, 1.05), (65.25, 1.07), (67.97, 1.06), (76.09, 1.05)]
SHAKE = [21.25, 65.9]
POSES = [(0.20, "abdos"), (2.30, "sceptique"), (5.20, "curieux"), (6.50, "explique"), (16.90, "non"), (22.70, "pointe"), (29.20, "abdos"),
         (39.50, "explique"), (46.10, "trois"), (48.00, "un"), (53.30, "deux"), (58.10, "trois"), (63.80, "choc"), (66.70, "pouce"),
         (71.80, "pouce"), (75.90, "app")]
KW = {"abdos", "abdominaux", "développés", "muscles", "pectoraux", "quadriceps", "hypertrophie", "tension", "mécanique", "difficulté",
      "répétitions", "100", "500", "même", "mouvement", "progression", "développer", "stabilisation", "grand", "droit", "tablettes",
      "obliques", "rotation", "flexion", "latérale", "bassin", "colonne", "trois", "changements", "premièrement", "deuxièmement",
      "troisièmement", "séries", "difficiles", "contrôlées", "résistance", "variante", "gainage", "stimulus", "entraînement", "abonne-toi",
      "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 22.62, 46.01, 63.80]
'''
    open(os.path.join(EP, "shots.py"), "w").write((head + plan_txt + tail + post).replace("#FFC93C", "#35C7FF"))
    print("shots ok")
    sfx = [["whoosh_in", 0.10]]
    for k, (t0, t1, key, fx, fy, mode, items) in enumerate(S, 1):
        if k > 1:
            tr = TR[(k - 2) % 3]
            sfx.append(["whoosh" if tr == "whip" else ("pop" if tr == "zoom" else "click"), round(t0, 2)])
        if items:
            sfx.append(["tick", items[0][1]])
    sfx += [["thump", 21.25], ["thump", 46.33], ["thump", 65.9], ["check", 29.90], ["notification", 17.40], ["shimmer", 76.09]]
    sfx = [x for x in sfx if not (71.0 <= x[1] <= 80.2 and x[0] != "shimmer")]
    sfx.sort(key=lambda x: x[1])
    p = json.load(open(os.path.join(EP, "plan.json"))) if os.path.exists(os.path.join(EP, "plan.json")) else {}
    p.update({"title": "Abdos 100", "sfx": sfx, "hits": [21.25, 46.33, 65.9],
              "blocks": [{"type": "myth", "start": 0.0, "end": 22.62}, {"type": "body", "start": 22.62, "end": 71.0}, {"type": "outro", "start": 71.0, "end": 79.4}]})
    json.dump(p, open(os.path.join(EP, "plan.json"), "w"), ensure_ascii=False, indent=1)
    print("plan ok", len(sfx))


if __name__ == "__main__":
    if sys.argv[1] == "cut":
        cut()
    else:
        write()
