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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#FFC93C")}</g></g>' for i in range(n))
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
A = "#FFC93C"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#FFC93C"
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
    ("s1", None, [("15 OU 16 HEURES", 0.42), ("TU COMMENCES", 1.78), ("À AVOIR UN GROS", 2.12)]),
    ("s2", "whip", [("COUP DE FATIGUE", 2.83), ("UNE SEULE ENVIE :", 3.79)]),
    ("s3", "zoom", [("MANGER", 4.67), ("DU CHOCOLAT", 5.00)]),
    ("s4", "flash", [("DES BISCUITS", 5.96), ("OU QUELQUE CHOSE", 6.86), ("DE SUCRÉ ?", 7.40)]),
    ("s5", "whip", [("TU TE DIS", 8.61), ("QUE TU MANQUES", 9.01), ("DE VOLONTÉ ?", 9.57)]),
    ("s6", "zoom", [("ATTENDS", 10.63), ("LE PROBLÈME", 11.58), ("VIENT PEUT-ÊTRE", 12.06), ("DE TON DÉJEUNER", 12.78)]),
    ("s7", "flash", [("TON REPAS", 14.23), ("TROP LÉGER", 14.87), ("PAS SUFFISAMMENT", 16.00), ("RASSASIÉ", 16.64)]),
    ("s8", "whip", [("TU PEUX AVOIR FAIM", 17.76), ("QUELQUES HEURES", 18.33), ("PLUS TARD", 18.81)]),
    ("s9", "zoom", [("QUAND TU ES FATIGUÉ", 19.85), ("LES ALIMENTS SUCRÉS", 20.98), ("ENCORE PLUS ATTIRANTS", 22.44)]),
    ("s10", "flash", [("TROIS PETITES ASTUCES", 24.22), ("À TESTER", 25.55)]),
    ("s11", "whip", [("PREMIÈREMENT", 26.52), ("AJOUTE", 27.34), ("DES PROTÉINES", 28.12), ("À TON DÉJEUNER", 28.62)]),
    ("s12", "zoom", [("ŒUFS", 30.07)]),
    ("s13", "flash", [("POULET", 30.70)]),
    ("s14", "whip", [("POISSON", 31.50)]),
    ("s15", "zoom", [("LENTILLES", 32.14)]),
    ("s16", "flash", [("DEUXIÈMEMENT", 33.43)]),
    ("s17", "whip", [("PENSE AUX FIBRES", 34.82), ("LÉGUMES", 35.52)]),
    ("s18", "zoom", [("FRUITS", 36.32)]),
    ("s19", "flash", [("FÉCULENTS COMPLETS", 37.12)]),
    ("s20", "whip", [("ILS CONTRIBUENT", 38.49), ("À TE RASSASIER", 39.13)]),
    ("s21", "zoom", [("TROISIÈMEMENT", 40.50), ("PRÉVOIS UNE COLLATION", 41.38), ("SI TU AS FAIM", 42.42), ("DANS L'APRÈS-MIDI", 42.78)]),
    ("s22", "flash", [("PAR EXEMPLE", 43.97), ("UN YAOURT NATURE", 44.85), ("UN FRUIT", 45.73), ("QUELQUES AMANDES", 46.20)]),
    ("s23", "whip", [("ET SURTOUT", 47.58), ("ARRÊTE DE CULPABILISER", 48.55), ("ENVIE DE SUCRE", 50.15)]),
    ("s24", "zoom", [("LE BUT", 51.58), ("CE N'EST PAS", 52.31), ("SUPPRIMER", 52.79), ("TES ENVIES", 53.51), ("LUTTER CONTRE", 56.01), ("TA FAIM", 56.49)]),
    ("s25", "flash", [("D'AUTRES ASTUCES", 58.02), ("MIEUX MANGER", 59.15), ("PRENDRE SOIN DE TOI", 59.95), ("ABONNE-TOI", 61.09), ("ON AVANCE ENSEMBLE", 62.14), ("UN PETIT PAS", 63.27)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:25]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s26", "s26", 64.50, D, "whip", *acc(
    ('<div id="s26-end"><img id="s26-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s26-name">CaliBodi</div>'
     '<div class="lab" id="s26-url">calibodi.com</div><div class="tag" id="s26-st">Play Store · App Store</div></div>',
     "#s26-end { position: absolute; inset: 0; }"
     "#s26-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s26-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s26-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s26-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s26-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(64.70));'
     'tl.fromTo("#s26-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(65.05));'
     'tl.fromTo("#s26-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(65.31));'
     'tl.fromTo("#s26-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(66.00));'))))
PUNCH = [(0.42, 1.06), (2.99, 1.07), (5.08, 1.07), (7.48, 1.06), (9.57, 1.07), (12.95, 1.07), (16.64, 1.06), (18.81, 1.06),
         (22.92, 1.07), (25.09, 1.06), (28.29, 1.07), (30.07, 1.08), (30.70, 1.08), (31.50, 1.08), (32.14, 1.08), (35.52, 1.06),
         (36.32, 1.07), (37.12, 1.07), (39.24, 1.06), (42.89, 1.06), (46.54, 1.07), (50.46, 1.07), (56.65, 1.06), (61.09, 1.06),
         (65.05, 1.05)]
SHAKE = [10.63, 47.58]
POSES = [(0.20, "fatigue"), (2.65, "fatigue"), (4.65, "nutrition"), (8.55, "sceptique"), (10.65, "explique"), (14.15, "explique"),
         (17.55, "curieux"), (19.75, "curieux"), (23.95, "pouce"), (26.55, "un"), (28.60, "nutrition"), (33.45, "deux"),
         (35.00, "nutrition"), (40.45, "trois"), (43.85, "nutrition"), (47.55, "non"), (51.55, "explique"), (57.55, "pouce"),
         (64.55, "app")]
KW = {"chocolat", "biscuits", "sucré", "volonté", "déjeuner", "léger", "rassasié", "faim", "fatigué", "sucrés", "attirants",
      "astuces", "protéines", "œufs", "poulet", "poisson", "lentilles", "fibres", "légumes", "fruits", "féculents", "rassasier",
      "collation", "yaourt", "amandes", "culpabiliser", "sucre", "envies", "lutter", "abonne-toi", "ensemble", "calibodi",
      "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 26.52, 40.34]
