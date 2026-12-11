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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#FF6B35")}</g></g>' for i in range(n))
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
A = "#FF6B35"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#FF6B35"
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
    ("s1", None, [('CHEZ TOI', 0.37)]),
    ("s2", 'whip', [('REPRENDRE LE SPORT', 1.81)]),
    ("s3", 'zoom', [('AU SOL', 3.48), ('DES POMPES', 4.26)]),
    ("s4", 'flash', [('IMPOSSIBLE', 5.56), ('DE REMONTER', 6.2)]),
    ("s5", 'whip', [('DEUXIÈME ESSAI', 7.74)]),
    ("s6", 'zoom', [('TROISIÈME ESSAI', 8.99)]),
    ("s7", 'flash', [('RIEN À FAIRE', 10.19)]),
    ("s8", 'whip', [('PAS ASSEZ DE FORCE', 12.91)]),
    ("s9", 'zoom', [('MAIS ATTENDS', 14.42)]),
    ("s10", 'flash', [('PAS DIRECT AU SOL', 16.47)]),
    ("s11", 'whip', [('3 ÉTAPES', 18.84)]),
    ("s12", 'zoom', [('1. CONTRE UN MUR', 21.41)]),
    ("s13", 'flash', [('MAINS À HAUTEUR', 23.04), ('DE POITRINE', 23.97)]),
    ("s14", 'whip', [('PIEDS EN ARRIÈRE', 25.33), ('CORPS ALIGNÉ', 27.42)]),
    ("s15", 'zoom', [('2. SUPPORT STABLE', 29.58)]),
    ("s16", 'flash', [('PLAN DE TRAVAIL', 31.34)]),
    ("s17", 'whip', [('SUPPORT BAS', 33.11)]),
    ("s18", 'zoom', [('PLUS DIFFICILE', 34.71)]),
    ("s19", 'flash', [('3. MAÎTRISE', 37.6)]),
    ("s20", 'whip', [('POMPES AU SOL', 39.2)]),
    ("s21", 'zoom', [('RÉPÉTITIONS PROPRES', 41.07)]),
    ("s22", 'flash', [("PAS 20 D'UN COUP", 43.05)]),
    ("s23", 'whip', [('ET SURTOUT', 44.28)]),
    ("s24", 'zoom', [('NE BRÛLE PAS', 45.37), ('LES ÉTAPES', 45.87)]),
    ("s25", 'flash', [('ADAPTE LA DIFFICULTÉ', 47.15)]),
    ("s26", 'whip', [('TON NIVEAU', 48.45), ('TA FORCE', 49.78)]),
    ("s27", 'zoom', [('RETIENS BIEN', 50.9)]),
    ("s28", 'flash', [('PAS FORCÉMENT AU SOL', 53.17)]),
    ("s29", 'whip', [('ABONNE-TOI', 54.77), ('PROGRESSE', 55.39)]),
    ("s30", 'zoom', [('DE ZÉRO', 57.41), ('ALLEZ, CIAO !', 58.38)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:30]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s31", "s31", 59.24, D, "whip", *acc(
    ('<div id="s31-end"><img id="s31-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s31-name">CaliBodi</div>'
     '<div class="lab" id="s31-url">calibodi.com</div><div class="tag" id="s31-st">Play Store · App Store</div></div>',
     "#s31-end { position: absolute; inset: 0; }"
     "#s31-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s31-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s31-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s31-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s31-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(59.44));'
     'tl.fromTo("#s31-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(59.79));'
     'tl.fromTo("#s31-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(60.05));'
     'tl.fromTo("#s31-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(60.74));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "POMPES : TU BLOQUES ?", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.9))
_add(10, big("s11", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 18.85, out=20.4))
_add(21, big("s22", "vg", "20", f"{_a} top: 1250px; font-size: 330px; color: {A}; {SH}", 43.07, out=44.2))

PUNCH = [(0.18, 1.05), (3.48, 1.06), (5.56, 1.08), (10.19, 1.06), (12.91, 1.06), (14.42, 1.05), (18.84, 1.08), (21.41, 1.06),
         (25.33, 1.05), (31.34, 1.06), (37.60, 1.06), (43.05, 1.07), (47.15, 1.05), (50.90, 1.06), (54.77, 1.05), (59.44, 1.05)]
SHAKE = [5.56, 18.84]
POSES = [(0.20, "fatigue"), (3.50, "curieux"), (5.50, "choc"), (7.35, "non"), (11.50, "sceptique"), (14.40, "pointe"), (18.55, "trois"),
         (20.95, "un"), (28.75, "deux"), (36.25, "trois"), (44.30, "explique"), (50.95, "pointe"), (54.80, "pouce"), (57.00, "pouce"), (59.30, "app")]
KW = {"pompes", "pompe", "mur", "sol", "force", "étapes", "support", "niveau", "difficile", "difficulté", "vingt", "zéro", "trois", "premièrement",
      "deuxièmement", "troisièmement", "poitrine", "aligné", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "impossible", "remonter"}
CHAPTERS = [0.0, 20.93, 28.7, 36.23]
