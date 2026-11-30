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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#9B6BFF")}</g></g>' for i in range(n))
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
A = "#9B6BFF"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#9B6BFF"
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
    ("s1", None, [("TU ES ÉPUISÉ", 0.18), ("TOUTE LA JOURNÉE", 0.82), ("DÈS QUE TU TE COUCHES", 2.02)]),
    ("s2", "whip", [("IMPOSSIBLE", 3.24), ("TROUVER LE SOMMEIL ?", 3.95)]),
    ("s3", "zoom", [("ET SI TON CAFÉ", 5.23), ("DE L'APRÈS-MIDI", 5.89), ("TE JOUAIT", 6.45), ("UN MAUVAIS TOUR ?", 7.16)]),
    ("s4", "flash", [("TU TE DIS", 8.77), ("PEUT-ÊTRE :", 9.17)]),
    ("s5", "whip", [("MOI, LE CAFÉ", 10.21), ("ÇA NE M'EMPÊCHE", 11.98), ("PAS DE DORMIR", 12.62)]),
    ("s6", "zoom", [("MAIS ATTENTION", 13.74), ("TU PEUX T'ENDORMIR", 14.95)]),
    ("s7", "flash", [("TOUT EN AYANT", 16.23), ("UN SOMMEIL", 16.89), ("MOINS RÉPARATEUR", 17.36)]),
    ("s8", "whip", [("LA CAFÉINE", 18.96), ("RESTE PLUSIEURS", 19.56), ("HEURES", 20.42), ("DANS TON CORPS", 20.49)]),
    ("s9", "zoom", [("MÊME SI", 21.61), ("TU NE RESSENS PLUS", 21.93), ("SON EFFET", 22.57), ("ELLE GÊNE", 23.47), ("TON SOMMEIL", 24.26)]),
    ("s10", "flash", [("VOICI UN PETIT TEST", 25.79), ("DÈS AUJOURD'HUI", 27.31)]),
    ("s11", "whip", [("PENDANT 1 SEMAINE", 28.67), ("AVANCE", 29.89), ("TON DERNIER CAFÉ", 30.92)]),
    ("s12", "zoom", [("NE PLUS EN BOIRE", 32.52), ("6 HEURES", 33.51), ("AVANT DE TE COUCHER", 34.12)]),
    ("s13", "flash", [("VOIRE PLUS TÔT", 35.16), ("SI TU ES SENSIBLE", 35.73)]),
    ("s14", "whip", [("BESOIN D'UNE", 37.73), ("BOISSON CHAUDE", 38.29), ("LE SOIR", 38.93)]),
    ("s15", "zoom", [("REMPLACE", 39.81), ("TON CAFÉ", 40.37), ("PAR UNE INFUSION", 40.95), ("SANS CAFÉINE", 41.50)]),
    ("s16", "flash", [("LE PLUS INTÉRESSANT", 43.02), ("COMPARER", 44.54)]),
    ("s17", "whip", [("TU T'ENDORS", 45.82), ("PLUS FACILEMENT ?", 46.23)]),
    ("s18", "zoom", [("TU TE RÉVEILLES", 47.67), ("MOINS FATIGUÉ ?", 48.10)]),
    ("s19", "flash", [("PAS FORCÉMENT", 49.54), ("BESOIN", 50.31), ("DE SUPPRIMER", 50.63), ("LE CAFÉ", 51.19)]),
    ("s20", "whip", [("PARFOIS", 52.16), ("IL SUFFIT", 53.14), ("DE LE BOIRE", 54.09), ("AU BON MOMENT", 54.59)]),
    ("s21", "zoom", [("D'AUTRES ASTUCES", 56.35), ("PRENDRE SOIN", 57.72), ("ABONNE-TOI", 58.78), ("UN PETIT PAS", 60.80), ("À LA FOIS", 61.15)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:21]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s22", "s22", 62.00, D, "flash", *acc(
    ('<div id="s22-end"><img id="s22-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s22-name">CaliBodi</div>'
     '<div class="lab" id="s22-url">calibodi.com</div><div class="tag" id="s22-st">Play Store · App Store</div></div>',
     "#s22-end { position: absolute; inset: 0; }"
     "#s22-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s22-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s22-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s22-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s22-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(62.15));'
     'tl.fromTo("#s22-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(62.55));'
     'tl.fromTo("#s22-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(62.85));'
     'tl.fromTo("#s22-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(63.50));'))))
PUNCH = [(0.43, 1.06), (1.14, 1.07), (3.95, 1.07), (5.55, 1.06), (7.59, 1.07), (11.01, 1.06), (12.70, 1.07), (15.06, 1.06),
         (17.60, 1.07), (19.12, 1.07), (20.89, 1.06), (22.13, 1.06), (24.42, 1.07), (27.48, 1.06), (30.19, 1.06), (33.51, 1.07),
         (38.29, 1.06), (41.03, 1.07), (44.54, 1.07), (46.38, 1.06), (50.74, 1.06), (54.85, 1.07), (58.78, 1.06), (62.55, 1.05)]
SHAKE = [12.12, 20.42]
POSES = [(0.20, "fatigue"), (3.25, "endormi"), (5.20, "curieux"), (7.90, "sceptique"), (10.25, "explique"), (13.75, "non"),
         (16.05, "explique"), (18.95, "choc"), (21.55, "pointe"), (25.55, "pouce"), (28.65, "pointe"), (31.95, "non"),
         (35.15, "explique"), (37.25, "nutrition"), (40.00, "pouce"), (43.05, "curieux"), (45.55, "endormi"), (47.45, "pouce"),
         (49.45, "pouce"), (52.15, "explique"), (55.75, "pointe"), (62.20, "app")]
KW = {"épuisé", "couches", "sommeil", "café", "l'après-midi", "caféine", "réparateur", "heures", "gêner", "effet", "test",
      "semaine", "dernier", "six", "coucher", "sensible", "boisson", "chaude", "infusion", "comparer", "endors", "fatigué",
      "supprimer", "moment", "abonne-toi", "ensemble", "dormir", "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 25.49, 49.34]
