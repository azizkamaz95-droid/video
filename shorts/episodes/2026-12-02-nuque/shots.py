# Footage: objects, places, clocks, feet and bikes (no women, no faces).
# hands and figures seen from behind only (no women, no faces, nothing sexual).


def src(sid, text, t):
    """small source line under the progress bar"""
    return (f'<div class="src" id="{sid}-src">Source : {text}</div>', "",
            f'tl.fromTo("#{sid}-src",{{opacity:0}},{{opacity:1,duration:.3,ease:"none"}},at({t}));')


def man(fill):
    return (f'<circle cx="50" cy="22" r="17" fill="{fill}" />'
            f'<path d="M20 96 V64 C20 47 33 42 50 42 C67 42 80 47 80 64 V96 Z" fill="{fill}" />')


def doc(fill):
    return (f'<path d="M18 4 H62 L84 26 V96 H18 Z" fill="{fill}" />'
            f'<path d="M30 44 H72 M30 58 H72 M30 72 H60" stroke="#141414" stroke-width="6" stroke-linecap="round" opacity=".5" />')


def row(sid, shape, n, hi, cell, y, fill="rgba(255,255,255,.35)"):
    """n icons in a row centred on the frame; the first `hi` light up (ids #sid-i0…)"""
    x0 = (1080 - n * cell) / 2
    g = "".join(f'<g transform="translate({x0 + i * cell:.0f} 0) scale({cell / 100 * .9:.3f})"><g class="ic" id="{sid}-i{i}">{shape(fill)}</g>'
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#FF4D4D")}</g></g>' for i in range(n))
    return f'<svg class="row" id="{sid}-row" viewBox="0 0 1080 {cell}" style="top:{y}px;height:{cell}px">{g}</svg>'


def hi_js(sid, n, t, stagger=.08):
    ids = ",".join(f'"#{sid}-h{i}"' for i in range(n))
    return f'tl.fromTo([{ids}],{{opacity:0,scale:.3,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:.2,ease:"back.out(3)",stagger:{stagger}}},at({t}));'


def acc(*parts):
    """merge accent pieces (html, css, js)"""
    return "".join(p[0] for p in parts), "".join(p[1] for p in parts), "".join(p[2] for p in parts)


def lab(sid, name, text, css, t, white=False, out=None):
    js = f'tl.fromTo("#{sid}-{name}",{{scale:2.4,opacity:0,rotation:-6}},{{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"}},at({t}));'
    if out:
        js += f'tl.fromTo("#{sid}-{name}",{{opacity:1}},{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({out}));'
    return (f'<div class="lab{" white" if white else ""}" id="{sid}-{name}">{text}</div>', f"#{sid}-{name} {{ {css} }}", js)


def big(sid, name, text, css, t, out=None):
    js = f'tl.fromTo("#{sid}-{name}",{{scale:2.8,opacity:0}},{{scale:1,opacity:1,duration:.26,ease:"power4.out"}},at({t}));'
    if out:
        js += f'tl.fromTo("#{sid}-{name}",{{opacity:1}},{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({out}));'
    return (f'<div class="big" id="{sid}-{name}">{text}</div>', f"#{sid}-{name} {{ {css} }}", js)


def tag(sid, name, text, css, t, out=None):
    js = f'tl.fromTo("#{sid}-{name}",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.3,ease:"back.out(2)"}},at({t}));'
    if out:
        js += f'tl.fromTo("#{sid}-{name}",{{opacity:1}},{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({out}));'
    return (f'<div class="tag" id="{sid}-{name}">{text}</div>', f"#{sid}-{name} {{ {css} }}", js)


def sources(sid, text, t):
    return src(sid, text, t)


def bubble(sid, name, text, css, t):
    return (f'<div class="bub" id="{sid}-{name}">{text}</div>',
            f"#{sid}-{name} {{ position: absolute; {css} padding: 22px 40px 28px; border-radius: 40px; background: #fff; color: #141414; font-family: \"Montserrat\", sans-serif; font-weight: 900; font-size: 64px; line-height: 1.02; box-shadow: 0 18px 40px rgba(0,0,0,.45); }}",
            f'tl.fromTo("#{sid}-{name}",{{scale:0,rotation:-10,transformOrigin:"20% 100%"}},{{scale:1,rotation:-2,duration:.35,ease:"back.out(2.4)"}},at({t}));')


C = "left: 0; width: 1080px; text-align: center;"
SH = "text-shadow: 0 20px 60px rgba(0,0,0,.65);"
A = "#FF4D4D"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#FF4D4D"
TOPS = [210, 420, 620, 810]


def fit(text, maxs=130, width=960):
    return int(max(50, min(maxs, width / (0.70 * len(text)))))


def mk(sid, items, shot_end):
    """items: [(text, t)] ; texts cycle over 4 rows, a row reused hides its previous text. kinds alternate accent/white/centre."""
    parts = []
    last = {}
    rows = []
    for i, (text, t) in enumerate(items):
        row = i % 4
        rows.append(row)
    # out time of item i = start of the next item sharing its row (else none)
    for i, (text, t) in enumerate(items):
        row = rows[i]
        out = next((items[j][1] for j in range(i + 1, len(items)) if rows[j] == row), None)
        size = fit(text, 130 if i % 3 != 2 else 110)
        top = TOPS[row]
        name = f"w{i}"
        if i % 3 == 2:
            parts.append(T(sid, name, text, top, size, t, out=out))
        else:
            left = max(30, int((1080 - 0.70 * size * len(text) - 60) / 2))
            parts.append(L(sid, name, text, left, top, size, t, white=(i % 3 == 1), out=out))
    return acc(*parts)


PLAN = [
    ("s1", None, [("TU TERMINES", 0.34), ("TA JOURNÉE", 0.74), ("LA NUQUE", 1.49), ("TOUTE TENDUE ?", 1.78)]),
    ("s2", "whip", [("TU TOURNES", 2.98), ("LA TÊTE", 3.14), ("ÇA TIRE ?", 4.03)]),
    ("s3", "zoom", [("TU PENSES", 5.15), ("QU'IL FAUT", 5.63), ("TE TENIR DROIT", 6.51), ("TOUTE LA JOURNÉE ?", 7.32)]),
    ("s4", "flash", [("EH BIEN", 9.58), ("PAS FORCÉMENT !", 9.88)]),
    ("s5", "whip", [("LE PROBLÈME", 11.41), ("CE N'EST PAS", 12.21), ("TOUJOURS", 12.61), ("TA POSTURE", 12.93)]),
    ("s6", "zoom", [("RESTER LONGTEMPS", 14.73), ("DANS LA MÊME POSITION", 15.34), ("SANS BOUGER", 16.54)]),
    ("s7", "flash", [("UNE PETITE ASTUCE", 17.98), ("À TESTER", 19.12), ("DÈS AUJOURD'HUI", 19.59)]),
    ("s8", "whip", [("TOUTES LES", 20.79), ("30 À 60 MINUTES", 21.19), ("UNE PETITE PAUSE", 22.96), ("DE MOUVEMENT", 23.84)]),
    ("s9", "zoom", [("PAS BESOIN", 24.72), ("D'UNE SÉANCE", 25.15), ("DE SPORT", 25.76)]),
    ("s10", "flash", [("LÈVE-TOI", 26.97), ("MARCHE", 27.48), ("QUELQUES INSTANTS", 27.77)]),
    ("s11", "whip", [("FAIS DOUCEMENT", 28.73), ("ROULER", 29.29), ("TES ÉPAULES", 29.53)]),
    ("s12", "zoom", [("TOURNE LA TÊTE", 30.57), ("DE CHAQUE CÔTÉ", 31.22), ("SANS FORCER", 32.18)]),
    ("s13", "flash", [("SI TU TRAVAILLES", 33.57), ("SUR TON TÉLÉPHONE", 34.18), ("ESSAIE DE LE REMONTER", 35.40), ("PLUS PRÈS", 36.43)]),
    ("s14", "whip", [("DE LA HAUTEUR", 37.08), ("DE TES YEUX", 37.39), ("PLUTÔT QUE", 38.19), ("LA TÊTE PENCHÉE", 38.75), ("DE LONGUES MINUTES", 39.95)]),
    ("s15", "zoom", [("LE PLUS IMPORTANT", 41.48), ("CE N'EST PAS", 42.84), ("LA POSTURE PARFAITE", 43.64), ("TOUTE LA JOURNÉE", 45.17)]),
    ("s16", "flash", [("DONNER", 46.61), ("RÉGULIÈREMENT", 46.85), ("À TON CORPS", 47.48), ("L'OCCASION DE BOUGER", 47.91)]),
    ("s17", "whip", [("LA PROCHAINE FOIS", 50.30), ("TA NUQUE SE RAIDIT", 51.18), ("NE RESTE PAS FIGÉ", 52.22), ("LA POSITION IDÉALE", 53.34)]),
    ("s18", "zoom", [("FAIS UNE PETITE PAUSE", 54.63), ("ET BOUGE", 55.85), ("DOUCEMENT", 56.10)]),
    ("s19", "flash", [("SI LA DOULEUR EST", 57.20), ("FORTE", 57.92), ("PERSISTANTE", 58.56), ("SYMPTÔMES INHABITUELS", 59.92), ("DEMANDE CONSEIL", 61.61), ("À UN PROFESSIONNEL", 62.27), ("DE SANTÉ", 63.05)]),
    ("s20", "whip", [("D'AUTRES ASTUCES", 64.74), ("PRENDRE SOIN DE TOI", 66.03), ("ABONNE-TOI", 67.89), ("ON AVANCE ENSEMBLE", 68.93), ("UN PETIT PAS", 70.05)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:20]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s21", "s21", 71.40, D, "zoom", *acc(
    ('<div id="s21-end"><img id="s21-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s21-name">CaliBodi</div>'
     '<div class="lab" id="s21-url">calibodi.com</div><div class="tag" id="s21-st">Play Store · App Store</div></div>',
     "#s21-end { position: absolute; inset: 0; }"
     "#s21-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s21-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s21-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s21-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s21-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(71.55));'
     'tl.fromTo("#s21-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(71.90));'
     'tl.fromTo("#s21-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(72.25));'
     'tl.fromTo("#s21-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(72.95));'))))
PUNCH = [(0.34, 1.06), (1.49, 1.07), (4.03, 1.07), (7.32, 1.06), (9.88, 1.08), (13.09, 1.07), (16.78, 1.06), (19.76, 1.06),
         (21.59, 1.07), (25.92, 1.06), (29.71, 1.06), (31.62, 1.06), (34.50, 1.06), (39.39, 1.07), (44.12, 1.06), (47.91, 1.07),
         (51.29, 1.07), (56.10, 1.06), (58.56, 1.07), (62.41, 1.06), (67.89, 1.06), (71.90, 1.05)]
SHAKE = [9.88, 51.61]
POSES = [(0.20, "fatigue"), (2.85, "sceptique"), (5.05, "curieux"), (9.55, "non"), (11.35, "explique"), (14.05, "explique"),
         (17.75, "pouce"), (20.75, "pointe"), (24.75, "pouce"), (26.95, "pointe"), (28.75, "biceps"), (30.55, "pointe"),
         (33.45, "explique"), (37.35, "explique"), (41.45, "explique"), (46.35, "pouce"), (49.65, "curieux"), (54.65, "pouce"),
         (57.15, "explique"), (64.25, "pouce"), (71.55, "app")]
KW = {"nuque", "tendue", "tête", "tire", "posture", "droit", "problème", "bouger", "astuce", "pause", "mouvement", "sport",
      "marche", "épaules", "forcer", "téléphone", "yeux", "penchée", "parfaite", "corps", "bouger", "raidir", "figé", "idéale",
      "douleur", "persistante", "inhabituels", "professionnel", "santé", "abonne-toi", "ensemble", "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 17.69, 41.39]
