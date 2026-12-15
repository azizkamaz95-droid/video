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
    ("s1", None, [('REPRENDRE LE SPORT', 0.77)]),
    ("s2", 'whip', [('TES SÉANCES', 2.46)]),
    ("s3", 'zoom', [('RÉGULIÈREMENT', 2.83)]),
    ("s4", 'flash', [('PUIS UN JOUR', 4.05)]),
    ("s5", 'whip', [('FATIGUÉ', 5.08)]),
    ("s6", 'zoom', [('CHOSES À FAIRE', 6.28)]),
    ("s7", 'flash', [('PAS DE SÉANCE', 8.13)]),
    ("s8", 'whip', [('TU CULPABILISES', 10.13)]),
    ("s9", 'zoom', [('PERDRE TES PROGRÈS', 12.22)]),
    ("s10", 'flash', [('PAS ASSEZ MOTIVÉ', 13.76)]),
    ("s11", 'whip', [('PAS LE TEMPS', 15.35)]),
    ("s12", 'zoom', [('FAUSSE ROUTE', 18.16)]),
    ("s13", 'flash', [('3 CHOSES', 19.85)]),
    ("s14", 'whip', [('1. TES MUSCLES', 22.34)]),
    ("s15", 'zoom', [('BESOIN DE TEMPS', 26.11), ('RÉCUPÉRER', 27.0)]),
    ("s16", 'flash', [("S'ADAPTER", 27.75)]),
    ("s17", 'whip', [('2. REPOS', 31.01)]),
    ("s18", 'zoom', [('PAS IMMOBILITÉ', 31.43)]),
    ("s19", 'flash', [('TU TE SENS BIEN', 33.74)]),
    ("s20", 'whip', [('UNE PETITE MARCHE', 35.1)]),
    ("s21", 'zoom', [('MOUVEMENTS DOUX', 35.78)]),
    ("s22", 'flash', [('3. ORGANISE', 38.73)]),
    ("s23", 'whip', [("À L'AVANCE", 39.77), ('JOURS SANS', 40.56)]),
    ("s24", 'zoom', [('MÊMES MUSCLES', 44.65)]),
    ("s25", 'flash', [('RETIENS BIEN', 46.53)]),
    ("s26", 'whip', [('MANQUER UNE SÉANCE', 48.18), ('PAS TON OBJECTIF', 49.94)]),
    ("s27", 'zoom', [('LA RÉGULARITÉ', 51.63)]),
    ("s28", 'flash', [('PAS TOUS LES JOURS', 53.63)]),
    ("s29", 'whip', [('SUR LA DURÉE', 55.88), ('SANS ÉPUISER', 56.54)]),
    ("s30", 'zoom', [('ABONNE-TOI', 58.23), ('PROGRESSE', 58.86)]),
    ("s31", 'flash', [('SANS TE DÉTRUIRE', 60.55), ('ALLEZ, CIAO !', 62.04)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:31]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s32", "s32", 62.71, D, "whip", *acc(
    ('<div id="s32-end"><img id="s32-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s32-name">CaliBodi</div>'
     '<div class="lab" id="s32-url">calibodi.com</div><div class="tag" id="s32-st">Play Store · App Store</div></div>',
     "#s32-end { position: absolute; inset: 0; }"
     "#s32-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s32-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s32-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s32-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s32-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(62.91));'
     'tl.fromTo("#s32-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(63.26));'
     'tl.fromTo("#s32-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(63.52));'
     'tl.fromTo("#s32-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(64.21));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "SÉANCE MANQUÉE : TU CULPABILISES ?", f"{_a} top: 118px; font-size: 46px;", 0.04, white=True, out=1.3))
_add(12, big("s13", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 19.9, out=21.4))

PUNCH = [(0.77, 1.05), (2.46, 1.05), (5.08, 1.06), (8.13, 1.06), (10.13, 1.07), (12.22, 1.05), (18.16, 1.08), (19.85, 1.07),
         (22.34, 1.05), (27.0, 1.05), (31.01, 1.05), (35.10, 1.05), (38.73, 1.05), (46.53, 1.06), (51.63, 1.05), (62.91, 1.05)]
SHAKE = [10.13, 19.85]
POSES = [(0.20, "curieux"), (5.00, "fatigue"), (9.35, "choc"), (13.40, "sceptique"), (16.75, "non"), (19.55, "trois"), (21.65, "un"),
         (29.55, "deux"), (37.70, "trois"), (45.60, "explique"), (50.95, "pointe"), (54.65, "pouce"), (58.30, "pouce"), (62.75, "app")]
KW = {"sport", "séances", "séance", "fatigué", "culpabilises", "progrès", "motivé", "fausse", "route", "muscles", "récupérer", "adapter", "repos", "immobilité",
      "marche", "mouvements", "renforcement", "musculaire", "régularité", "objectif", "durée", "épuiser", "détruire", "premièrement", "deuxièmement",
      "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "entraînement", "entraîner"}
CHAPTERS = [0.0, 21.62, 29.49, 37.67]
