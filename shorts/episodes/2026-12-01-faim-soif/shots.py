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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#B6F23B")}</g></g>' for i in range(n))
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
A = "#B6F23B"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#B6F23B"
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
    ("s1", None, [("TU AS SOUVENT ENVIE", 0.25), ("DE GRIGNOTER", 1.06), ("ENTRE LES REPAS ?", 1.63)]),
    ("s2", "whip", [("TU OUVRES", 2.92), ("LE PLACARD", 3.30), ("TU CHERCHES", 4.26), ("QUELQUE CHOSE", 4.50), ("À MANGER", 5.00)]),
    ("s3", "zoom", [("ALORS QUE", 5.72), ("TU VIENS DE BOIRE", 6.14), ("TROP PEU", 7.39), ("AUJOURD'HUI ?", 7.73)]),
    ("s4", "flash", [("ATTENTION", 8.85), ("JE NE TE DIS PAS", 9.71), ("CHAQUE FRINGALE", 10.43), ("EST UNE SOIF", 11.09), ("DÉGUISÉE", 11.64)]),
    ("s5", "whip", [("UNE LÉGÈRE", 12.70), ("DÉSHYDRATATION", 13.24), ("CONFONDUE", 14.76), ("AVEC LA FAIM", 15.42)]),
    ("s6", "zoom", [("UN PETIT RÉFLEXE", 17.73), ("À ESSAYER", 18.79)]),
    ("s7", "flash", [("PROCHAINE FOIS", 20.13), ("ENVIE DE GRIGNOTER", 20.95), ("QUELQUES SECONDES", 22.30), ("POUR TE DEMANDER", 22.94)]),
    ("s8", "whip", [("J'AI VRAIMENT FAIM ?", 24.25), ("OU OUBLIÉ DE BOIRE", 25.42), ("DEPUIS PLUSIEURS HEURES ?", 26.50)]),
    ("s9", "zoom", [("SI TU AS SOIF", 28.00), ("BOIS UN VERRE D'EAU", 28.79), ("PRENDS LE TEMPS", 29.43), ("DE VOIR COMMENT TU TE SENS", 30.07)]),
    ("s10", "flash", [("AUTRE ASTUCE", 31.78), ("GARDE UNE BOUTEILLE", 32.96), ("PRÈS DE TOI", 33.61), ("QUELQUES GORGÉES", 34.73), ("À DES MOMENTS PRÉCIS", 35.47)]),
    ("s11", "whip", [("AU RÉVEIL", 37.25)]),
    ("s12", "zoom", [("AU DÉJEUNER", 37.97)]),
    ("s13", "flash", [("AU RETOUR", 38.94), ("DU TRAVAIL", 39.23)]),
    ("s14", "whip", [("MAIS ATTENTION", 40.65), ("VRAIMENT FAIM", 41.86), ("MANGE !", 42.76)]),
    ("s15", "zoom", [("L'EAU", 43.51), ("NE REMPLACE PAS", 43.72), ("UN REPAS", 44.38)]),
    ("s16", "flash", [("LE BUT", 45.49), ("MIEUX RECONNAÎTRE", 47.33), ("LES BESOINS", 48.09), ("DE TON CORPS", 48.54)]),
    ("s17", "whip", [("ET TOI", 49.92), ("TU PENSES À BOIRE", 50.62), ("RÉGULIÈREMENT ?", 51.27), ("TU ATTENDS", 52.31), ("D'AVOIR SOIF ?", 52.95)]),
    ("s18", "zoom", [("D'AUTRES ASTUCES", 54.64), ("PRENDRE SOIN", 56.02), ("DE TA SANTÉ", 56.58), ("ABONNE-TOI", 57.33), ("ON AVANCE ENSEMBLE", 58.38), ("UN PETIT PAS", 59.51)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:18]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s19", "s19", 60.90, D, "flash", *acc(
    ('<div id="s19-end"><img id="s19-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s19-name">CaliBodi</div>'
     '<div class="lab" id="s19-url">calibodi.com</div><div class="tag" id="s19-st">Play Store · App Store</div></div>',
     "#s19-end { position: absolute; inset: 0; }"
     "#s19-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s19-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s19-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s19-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s19-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(60.95));'
     'tl.fromTo("#s19-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(61.30));'
     'tl.fromTo("#s19-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(61.64));'
     'tl.fromTo("#s19-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(62.35));'))))
PUNCH = [(0.34, 1.06), (1.06, 1.07), (3.30, 1.06), (7.39, 1.07), (11.40, 1.06), (11.64, 1.07), (13.24, 1.07), (18.40, 1.06),
         (20.95, 1.06), (24.70, 1.07), (28.79, 1.07), (33.37, 1.06), (35.05, 1.06), (37.25, 1.07), (42.76, 1.07), (43.51, 1.06),
         (48.86, 1.06), (51.27, 1.06), (52.95, 1.07), (57.33, 1.06), (61.64, 1.05)]
SHAKE = [11.64, 42.76]
POSES = [(0.20, "curieux"), (2.85, "sceptique"), (5.75, "curieux"), (8.90, "explique"), (12.55, "explique"), (16.95, "pouce"),
         (19.95, "pointe"), (24.05, "curieux"), (27.95, "pouce"), (31.75, "pointe"), (37.05, "pointe"), (40.55, "nutrition"),
         (43.55, "non"), (45.45, "explique"), (49.85, "curieux"), (54.25, "pouce"), (60.95, "app")]
KW = {"grignoter", "placard", "boire", "soif", "déguisée", "déshydratation", "faim", "réflexe", "verre", "eau", "d'eau", "bouteille",
      "gorgées", "réveil", "déjeuner", "travail", "mange", "repas", "besoins", "corps", "régulièrement", "santé", "abonne-toi",
      "ensemble", "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 16.93, 40.43]
