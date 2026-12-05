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
    ("s1", None, [("TON ASSIETTE", 0.34), ("EN 5 MINUTES", 1.16)]),
    ("s2", "whip", [("ET JUSTE APRÈS", 2.26), ("ENCORE ENVIE", 3.00), ("DE MANGER ?", 3.47)]),
    ("s3", "zoom", [("TU TE RESSERS", 4.43), ("PARFOIS", 4.91), ("TON REPAS", 6.20)]),
    ("s4", "flash", [("ET SI LE PROBLÈME", 7.66), ("VENAIT DE TA", 8.53), ("VITESSE", 9.20), ("POUR MANGER ?", 9.57)]),
    ("s5", "whip", [("ATTENTION", 10.71), ("CE N'EST PAS", 11.66), ("FORCÉMENT", 12.01)]),
    ("s6", "zoom", [("VOLONTÉ", 13.26), ("GROS APPÉTIT", 14.79)]),
    ("s7", "flash", [("TU MANGES", 16.15), ("TRÈS VITE", 16.63), ("MOINS DE TEMPS", 17.44), ("CERVEAU", 18.48)]),
    ("s8", "whip", [("SIGNAUX", 19.52), ("DE SATIÉTÉ", 20.00), ("ENVOYÉS PAR TON CORPS", 20.50)]),
    ("s9", "zoom", [("ALORS", 22.19), ("UNE PETITE ASTUCE", 22.98), ("À TESTER", 24.04), ("PROCHAIN REPAS", 24.98)]),
    ("s10", "flash", [("PREMIÈRE CHOSE", 26.43)]),
    ("s11", "whip", [("POSE TES COUVERTS", 27.47), ("ENTRE LES BOUCHÉES", 28.12)]),
    ("s12", "zoom", [("TOUT BÊTE", 29.71), ("MAIS ÇA RALENTIT", 30.51)]),
    ("s13", "flash", [("DEUXIÈME CHOSE", 32.35)]),
    ("s14", "whip", [("PRENDS LE TEMPS", 33.40), ("DE BIEN MÂCHER", 34.04)]),
    ("s15", "zoom", [("ÉVITE DE MANGER", 35.17), ("SYSTÉMATIQUEMENT", 35.88)]),
    ("s16", "flash", [("DEVANT TON TÉLÉPHONE", 36.84)]),
    ("s17", "whip", [("OU LA TÉLÉVISION", 38.04)]),
    ("s18", "zoom", [("TROISIÈME CHOSE", 39.26)]),
    ("s19", "flash", [("FAIS DURER", 40.46), ("TON REPAS", 41.33)]),
    ("s20", "whip", [("TERMINER TON ASSIETTE", 43.09), ("LE PLUS VITE", 43.65)]),
    ("s21", "zoom", [("PAS BESOIN", 45.49), ("DE MANGER MOINS", 46.09)]),
    ("s22", "flash", [("MANGE PLUS", 47.67), ("TRANQUILLEMENT", 48.62), ("OBSERVE", 49.52), ("LA DIFFÉRENCE", 49.98)]),
    ("s23", "whip", [("PARFOIS", 51.26), ("CE QUE TU MANGES", 53.06), ("LA FAÇON", 53.83), ("DONT TU LE MANGES", 54.40)]),
    ("s24", "zoom", [("D'AUTRES ASTUCES", 56.16), ("MIEUX MANGER", 57.48), ("SOIN DE TOI", 58.42), ("ABONNE-TOI", 59.32)]),
    ("s25", "flash", [("ON AVANCE ENSEMBLE", 60.28), ("UN PETIT PAS", 61.49), ("À LA FOIS", 61.91)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:25]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s26", "s26", 62.70, D, "whip", *acc(
    ('<div id="s26-end"><img id="s26-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s26-name">CaliBodi</div>'
     '<div class="lab" id="s26-url">calibodi.com</div><div class="tag" id="s26-st">Play Store · App Store</div></div>',
     "#s26-end { position: absolute; inset: 0; }"
     "#s26-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s26-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s26-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s26-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s26-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(62.90));'
     'tl.fromTo("#s26-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(63.25));'
     'tl.fromTo("#s26-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(63.51));'
     'tl.fromTo("#s26-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(64.20));'))))
PUNCH = [(3.47, 1.07), (6.55, 1.06), (9.66, 1.07), (14.96, 1.07), (16.79, 1.06), (21.13, 1.07), (25.50, 1.06), (28.59, 1.07),
         (31.15, 1.07), (34.23, 1.07), (38.04, 1.06), (41.52, 1.06), (44.37, 1.06), (46.78, 1.06), (49.98, 1.07), (54.67, 1.07),
         (59.32, 1.06), (62.12, 1.06), (63.25, 1.05)]
SHAKE = [10.71, 53.83]
POSES = [(0.20, "sceptique"), (4.25, "curieux"), (7.55, "explique"), (10.65, "non"), (16.10, "choc"), (19.45, "explique"),
         (22.20, "pouce"), (26.40, "un"), (32.30, "deux"), (36.85, "non"), (39.25, "trois"), (43.10, "nutrition"),
         (47.60, "pouce"), (51.30, "explique"), (56.20, "pointe"), (62.75, "app")]
KW = {"manger", "vite", "vitesse", "assiette", "cerveau", "satiété", "couverts", "bouchées", "ralentir", "ralentit", "mâcher",
      "téléphone", "télévision", "durer", "tranquillement", "différence", "façon", "abonne-toi", "ensemble", "appétit", "volonté",
      "repas", "minutes", "calibodi", "calibodicom", "calibodi.com", "mange", "manges", "ressers"}
CHAPTERS = [0.0, 26.3, 51.2]
