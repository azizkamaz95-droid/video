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
    ("s1", None, [('TU PRÉPARES', 0.29)]),
    ("s2", 'whip', [("HUILE D'OLIVE", 2.09)]),
    ("s3", 'zoom', [('DANS TA POÊLE', 3.07)]),
    ("s4", 'flash', [('SUR TES LÉGUMES', 3.87)]),
    ("s5", 'whip', [('DANS TA SALADE', 4.83)]),
    ("s6", 'zoom', [('UN PETIT FILET', 6.52)]),
    ("s7", 'flash', [('BON POUR LA SANTÉ', 8.85)]),
    ("s8", 'whip', [('PAS TORT', 10.85)]),
    ("s9", 'zoom', [("HUILE D'OLIVE", 12.62)]),
    ("s10", 'flash', [('GRAISSES INSATURÉES', 14.14)]),
    ("s11", 'whip', [('POUR TON CŒUR', 16.23)]),
    ("s12", 'zoom', [('MAIS ATTENTION', 18.22)]),
    ("s13", 'flash', [('SANS LIMITE', 20.65)]),
    ("s14", 'whip', [('3 CONSEILS', 22.29)]),
    ("s15", 'zoom', [('1. UNE CUILLÈRE', 24.9)]),
    ("s16", 'flash', [('DOSER TON HUILE', 25.96)]),
    ("s17", 'whip', [('DEPUIS LA BOUTEILLE', 27.87)]),
    ("s18", 'zoom', [("PAS TROP D'HUILE", 29.48)]),
    ("s19", 'flash', [('2. VARIE', 32.12)]),
    ("s20", 'whip', [('LES HUILES', 32.7), ("L'HUILE D'OLIVE", 33.8)]),
    ("s21", 'zoom', [('COLZA', 35.49)]),
    ("s22", 'flash', [('NOIX', 36.0)]),
    ("s23", 'whip', [('OMÉGA-3', 37.19)]),
    ("s24", 'zoom', [('3. ATTENTION', 40.47), ('CUMULÉES', 41.42)]),
    ("s25", 'flash', [('LA CUISSON', 42.62)]),
    ("s26", 'whip', [("L'ASSAISONNEMENT", 43.3)]),
    ("s27", 'zoom', [('LES SAUCES', 44.3)]),
    ("s28", 'flash', [('PLUSIEURS FOIS', 46.55), ('MÊME REPAS', 47.3)]),
    ("s29", 'whip', [('RETIENS BIEN', 48.63)]),
    ("s30", 'zoom', [('MATIÈRES GRASSES', 51.31)]),
    ("s31", 'flash', [('TON CORPS', 52.24)]),
    ("s32", 'whip', [('LES BONNES', 54.16)]),
    ("s33", 'zoom', [('LES QUANTITÉS', 55.12)]),
    ("s34", 'flash', [('UN BON ALIMENT', 56.59)]),
    ("s35", 'whip', [('LE DOSER', 59.15)]),
    ("s36", 'zoom', [('ABONNE-TOI', 60.21), ('MIEUX MANGER', 62.48)]),
    ("s37", 'flash', [('ALLEZ, CIAO !', 63.74)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:37]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s38", "s38", 64.52, D, "whip", *acc(
    ('<div id="s38-end"><img id="s38-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s38-name">CaliBodi</div>'
     '<div class="lab" id="s38-url">calibodi.com</div><div class="tag" id="s38-st">Play Store · App Store</div></div>',
     "#s38-end { position: absolute; inset: 0; }"
     "#s38-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s38-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s38-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s38-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s38-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(64.72));'
     'tl.fromTo("#s38-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(65.07));'
     'tl.fromTo("#s38-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(65.33));'
     'tl.fromTo("#s38-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(66.02));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "HUILE D'OLIVE : SANS LIMITE ?", f"{_a} top: 118px; font-size: 52px;", 0.04, white=True, out=1.3))
_add(13, big("s14", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 22.35, out=23.6))

PUNCH = [(0.29, 1.05), (2.09, 1.05), (3.07, 1.05), (6.52, 1.06), (8.85, 1.05), (12.62, 1.05), (16.23, 1.06), (18.22, 1.07),
         (22.29, 1.08), (24.90, 1.05), (32.12, 1.05), (37.19, 1.06), (40.47, 1.05), (46.55, 1.05), (51.31, 1.06), (64.72, 1.05)]
SHAKE = [18.22, 22.29]
POSES = [(0.20, "curieux"), (4.60, "nutrition"), (8.40, "pouce"), (12.30, "explique"), (18.10, "choc"), (22.05, "trois"), (23.75, "un"),
         (31.30, "deux"), (39.05, "trois"), (48.60, "pointe"), (52.10, "explique"), (56.40, "pouce"), (60.25, "pouce"), (64.60, "app")]
KW = {"huile", "huiles", "olive", "poêle", "légumes", "salade", "santé", "graisses", "insaturées", "cardiovasculaire", "limite", "cuillère", "doser",
      "bouteille", "colza", "noix", "oméga-3", "quantités", "cumulées", "cuisson", "assaisonnement", "sauces", "grasses", "premièrement", "deuxièmement",
      "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "aliment"}
CHAPTERS = [0.0, 23.70, 31.24, 39.02]
