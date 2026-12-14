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
    ("s1", None, [('TES COURSES', 0.58)]),
    ("s2", 'whip', [('LES YAOURTS', 1.89)]),
    ("s3", 'zoom', [('LES DESSERTS', 2.82)]),
    ("s4", 'flash', [('BARRES PROTÉINÉES', 3.54)]),
    ("s5", 'whip', [('TU CHOISIS', 4.58)]),
    ("s6", 'zoom', [('« HIGH PROTEIN »', 5.74)]),
    ("s7", 'flash', [("SUR L'EMBALLAGE", 7.05)]),
    ("s8", 'whip', [('FORCÉMENT MEILLEUR', 9.15)]),
    ("s9", 'zoom', [('TA SANTÉ', 10.36)]),
    ("s10", 'flash', [('TES MUSCLES', 11.35)]),
    ("s11", 'whip', [('MAIS ATTENTION', 12.66)]),
    ("s12", 'zoom', [('RICHE EN PROTÉINES', 14.04)]),
    ("s13", 'flash', [('PAS ÉQUILIBRÉ', 15.2)]),
    ("s14", 'whip', [('3 CHOSES À VÉRIFIER', 17.89)]),
    ("s15", 'zoom', [('1. REGARDE', 20.89)]),
    ("s16", 'flash', [('POUR 100 G', 22.46)]),
    ("s17", 'whip', [('PAS LES GROS CHIFFRES', 25.18)]),
    ("s18", 'zoom', [('2. REGARDE', 28.47)]),
    ("s19", 'flash', [('LES SUCRES', 28.95)]),
    ("s20", 'whip', [('GRAS SATURÉS', 29.99)]),
    ("s21", 'zoom', [('TABLEAU NUTRITIONNEL', 30.91)]),
    ("s22", 'flash', [('COMPARE', 32.0), ('VERSION CLASSIQUE', 33.12)]),
    ("s23", 'whip', [('3. LA LISTE', 36.02)]),
    ("s24", 'zoom', [('INGRÉDIENTS', 36.58), ('ORDRE DÉCROISSANT', 38.49)]),
    ("s25", 'flash', [('CE QUI COMPOSE', 41.14), ('TON PRODUIT', 42.02)]),
    ("s26", 'whip', [('RAPPELLE-TOI', 43.7), ('LES ŒUFS', 45.72)]),
    ("s27", 'zoom', [('LE POISSON', 46.51)]),
    ("s28", 'flash', [('LENTILLES', 47.23)]),
    ("s29", 'whip', [('POIS CHICHES', 48.51)]),
    ("s30", 'zoom', [('LAITIERS NATURE', 49.51)]),
    ("s31", 'flash', [('PAS BESOIN', 51.35), ('ÉTIQUETTE SPORTIVE', 52.86)]),
    ("s32", 'whip', [('BIEN MANGER', 53.96)]),
    ("s33", 'zoom', [('APPRENDS À LIRE', 55.57)]),
    ("s34", 'flash', [("CE QU'ON TE PROMET", 57.5), ("SUR L'EMBALLAGE", 58.37)]),
    ("s35", 'whip', [('ABONNE-TOI', 59.76), ('MIEUX MANGER', 60.9)]),
    ("s36", 'zoom', [('BONS CHOIX', 62.08), ('ALLEZ, CIAO !', 63.6)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:36]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s37", "s37", 64.63, D, "whip", *acc(
    ('<div id="s37-end"><img id="s37-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s37-name">CaliBodi</div>'
     '<div class="lab" id="s37-url">calibodi.com</div><div class="tag" id="s37-st">Play Store · App Store</div></div>',
     "#s37-end { position: absolute; inset: 0; }"
     "#s37-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s37-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s37-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s37-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s37-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(64.83));'
     'tl.fromTo("#s37-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(65.18));'
     'tl.fromTo("#s37-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(65.44));'
     'tl.fromTo("#s37-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(66.13));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "« HIGH PROTEIN » : UN PIÈGE ?", f"{_a} top: 118px; font-size: 52px;", 0.04, white=True, out=1.2))
_add(13, big("s14", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 17.9, out=19.4))
_add(15, big("s16", "cent", "100 g", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 22.5, out=23.4))

PUNCH = [(0.58, 1.05), (1.89, 1.05), (3.54, 1.05), (5.74, 1.08), (9.15, 1.05), (11.35, 1.06), (14.04, 1.05), (17.89, 1.08),
         (20.89, 1.05), (22.46, 1.06), (28.47, 1.05), (32.0, 1.05), (36.02, 1.05), (43.70, 1.06), (51.35, 1.05), (64.83, 1.05)]
SHAKE = [5.74, 17.89]
POSES = [(0.20, "curieux"), (4.50, "choc"), (8.55, "sceptique"), (12.50, "non"), (14.90, "pointe"), (17.60, "trois"), (20.25, "un"),
         (27.40, "deux"), (34.98, "trois"), (43.35, "nutrition"), (50.95, "explique"), (55.20, "pouce"), (59.80, "pouce"), (64.70, "app")]
KW = {"protein", "protéines", "protéinées", "yaourts", "desserts", "barres", "emballage", "équilibré", "grammes", "chiffres", "sucres", "gras", "saturés",
      "tableau", "ingrédients", "œufs", "poisson", "lentilles", "pois", "chiches", "laitiers", "étiquette", "premièrement", "deuxièmement", "troisièmement",
      "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "promet", "muscles"}
CHAPTERS = [0.0, 20.21, 27.35, 34.96]
