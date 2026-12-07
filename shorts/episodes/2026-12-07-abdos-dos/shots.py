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
    ("s1", None, [("TRAVAILLER", 0.50), ("TES ABDOS", 0.90)]),
    ("s2", "whip", [("LES CRUNCHS", 2.35), ("LES RELEVÉS DE JAMBES", 3.42)]),
    ("s3", "zoom", [("TON BAS DU DOS", 4.92), ("QUI TIRE ?", 5.56)]),
    ("s4", "flash", [("LE PIRE", 6.78), ("TU CONTINUES", 7.89), ("C'EST NORMAL ?", 9.25)]),
    ("s5", "whip", [("ATTENDS", 10.78), ("TU FAIS DES ABDOS", 11.66), ("TU SENS SURTOUT", 12.62)]),
    ("s6", "zoom", [("TON DOS", 13.06), ("CE N'EST PAS", 14.23), ("TES ABDOS", 15.03), ("QUI TRAVAILLENT", 15.52)]),
    ("s7", "flash", [("EXERCICES", 17.78), ("TROP DIFFICILES", 18.50), ("POUR TON NIVEAU", 19.45)]),
    ("s8", "whip", [("UNE GÊNE", 20.50), ("BAS DU DOS", 21.38)]),
    ("s9", "zoom", [("ESSAIE PLUTÔT", 22.68), ("3 PETITS CHANGEMENTS", 23.63)]),
    ("s10", "flash", [("PREMIÈREMENT", 25.31), ("PAS 50 RÉPÉTITIONS", 26.52)]),
    ("s11", "whip", [("FAIS-EN MOINS", 28.53), ("CONTRÔLE", 29.49), ("CHAQUE MOUVEMENT", 29.89)]),
    ("s12", "zoom", [("DEUXIÈMEMENT", 31.34), ("RÉDUIS", 32.06), ("L'AMPLITUDE", 32.36)]),
    ("s13", "flash", [("PAS BESOIN", 33.54), ("DE LEVER LES JAMBES", 34.23), ("TRÈS HAUT", 34.87), ("NI FORCER", 35.22)]),
    ("s14", "whip", [("TROISIÈMEMENT", 37.29)]),
    ("s15", "zoom", [("LE DEAD BUG", 38.21)]),
    ("s16", "flash", [("ALLONGÉ SUR LE DOS", 39.30), ("GENOUX PLIÉS", 40.73)]),
    ("s17", "whip", [("TENDS LENTEMENT", 41.85), ("UN BRAS", 42.35), ("LA JAMBE OPPOSÉE", 42.82), ("CHANGE DE CÔTÉ", 43.62)]),
    ("s18", "zoom", [("SANS CAMBRER", 44.74), ("LE DOS", 45.18)]),
    ("s19", "flash", [("LE BUT", 46.27), ("PAS DE SOUFFRIR", 47.33), ("POUR AVOIR DES ABDOS", 48.03)]),
    ("s20", "whip", [("LES TRAVAILLER", 49.56), ("CORRECTEMENT", 50.36)]),
    ("s21", "zoom", [("SI LA DOULEUR", 51.66), ("PERSISTE", 52.37)]),
    ("s22", "flash", [("ARRÊTE", 53.43), ("DEMANDE L'AVIS", 54.54), ("D'UN PROFESSIONNEL", 55.18), ("DE SANTÉ", 55.98)]),
    ("s23", "whip", [("ABONNE-TOI", 57.04), ("D'AUTRES CONSEILS", 57.75), ("SIMPLES", 58.40), ("PRATIQUES", 58.96)]),
    ("s24", "zoom", [("ON AVANCE", 59.94), ("ENSEMBLE", 60.34)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:24]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s25", "s25", 61.30, D, "whip", *acc(
    ('<div id="s25-end"><img id="s25-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s25-name">CaliBodi</div>'
     '<div class="lab" id="s25-url">calibodi.com</div><div class="tag" id="s25-st">Play Store · App Store</div></div>',
     "#s25-end { position: absolute; inset: 0; }"
     "#s25-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s25-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s25-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s25-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s25-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(61.50));'
     'tl.fromTo("#s25-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(61.85));'
     'tl.fromTo("#s25-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(62.11));'
     'tl.fromTo("#s25-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(62.80));'))))
PUNCH = [(1.16, 1.07), (3.87, 1.07), (5.72, 1.07), (9.52, 1.06), (13.39, 1.07), (16.32, 1.06), (21.75, 1.07), (24.27, 1.06),
         (27.59, 1.07), (30.21, 1.06), (32.36, 1.07), (36.35, 1.06), (38.40, 1.08), (45.27, 1.07), (48.61, 1.07), (50.36, 1.06),
         (56.06, 1.06), (58.96, 1.06), (60.34, 1.06), (61.50, 1.05)]
SHAKE = [10.78, 47.33]
POSES = [(0.20, "abdos"), (2.30, "crunch"), (4.60, "enerve"), (6.70, "fatigue"), (10.75, "sceptique"), (13.10, "non"),
         (17.30, "explique"), (20.40, "choc"), (22.60, "pouce"), (25.30, "un"), (31.30, "deux"), (37.30, "trois"),
         (39.30, "explique"), (46.30, "pouce"), (51.60, "non"), (53.50, "pointe"), (57.00, "pouce"), (61.35, "app")]
KW = {"abdos", "crunchs", "jambes", "dos", "tire", "normal", "difficiles", "gêne", "changements", "répétitions", "mouvement",
      "amplitude", "dead", "bug", "lentement", "cambrer", "souffrir", "correctement", "douleur", "professionnel", "santé",
      "abonne-toi", "ensemble", "conseils", "calibodi", "calibodicom", "calibodi.com", "travaillent", "travailler"}
CHAPTERS = [0.0, 22.5, 46.2]
