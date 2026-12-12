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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#3DE0C0")}</g></g>' for i in range(n))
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
A = "#3DE0C0"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#3DE0C0"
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
    ("s1", None, [('IL EST MIDI', 0.37)]),
    ("s2", 'whip', [('PLEIN DE CHOSES', 1.3)]),
    ("s3", 'zoom', [('VITE À MANGER', 3.09)]),
    ("s4", 'flash', [("RETOUR À L'ORDI", 5.01)]),
    ("s5", 'whip', [('TU MANGES', 7.74), ('TES MESSAGES', 9.23)]),
    ("s6", 'zoom', [('TES MAILS', 10.43)]),
    ("s7", 'flash', [('LA SUITE', 12.03)]),
    ("s8", 'whip', [('TON DÉJEUNER', 15.16)]),
    ("s9", 'zoom', [('ÉQUILIBRÉ ?', 16.22)]),
    ("s10", 'flash', [('3 ASTUCES', 17.72)]),
    ("s11", 'whip', [('MANQUE DE TEMPS', 20.37)]),
    ("s12", 'zoom', [('1. ASSOCIE', 21.57), ('DES PROTÉINES', 23.73)]),
    ("s13", 'flash', [('DES LÉGUMES', 24.85), ('DES FÉCULENTS', 25.33)]),
    ("s14", 'whip', [('DU RIZ', 27.34)]),
    ("s15", 'zoom', [('DES ŒUFS', 28.32)]),
    ("s16", 'flash', [('LÉGUMES CUITS', 29.11)]),
    ("s17", 'whip', [('RAPIDE', 30.95), ('COMPLET', 31.74)]),
    ("s18", 'zoom', [('2. PRÉPARE', 33.84), ('PORTION EN PLUS', 34.33)]),
    ("s19", 'flash', [('AU DÎNER', 35.53), ('POUR LE LENDEMAIN', 37.3)]),
    ("s20", 'whip', [('TU GAGNES DU TEMPS', 39.46), ('PLUS DE CHOIX', 40.99)]),
    ("s21", 'zoom', [('3. UNE PAUSE', 44.36)]),
    ("s22", 'flash', [("LOIN DE L'ÉCRAN", 47.44), ('PRENDS LE TEMPS', 48.86)]),
    ("s23", 'whip', [('RETIENS BIEN', 50.33)]),
    ("s24", 'zoom', [('PAS FORCÉMENT', 52.74), ('CUISINER 1 H', 53.35)]),
    ("s25", 'flash', [('PETITES HABITUDES', 55.6)]),
    ("s26", 'whip', [('LA DIFFÉRENCE', 57.45)]),
    ("s27", 'zoom', [('ABONNE-TOI', 59.07), ('CONSEILS SIMPLES', 60.34)]),
    ("s28", 'flash', [('TA SANTÉ', 61.95)]),
    ("s29", 'whip', [('ALLEZ, CIAO !', 63.71)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:29]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s30", "s30", 64.58, D, "whip", *acc(
    ('<div id="s30-end"><img id="s30-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s30-name">CaliBodi</div>'
     '<div class="lab" id="s30-url">calibodi.com</div><div class="tag" id="s30-st">Play Store · App Store</div></div>',
     "#s30-end { position: absolute; inset: 0; }"
     "#s30-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s30-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s30-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s30-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s30-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(64.78));'
     'tl.fromTo("#s30-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(65.13));'
     'tl.fromTo("#s30-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(65.39));'
     'tl.fromTo("#s30-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(66.08));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "TON DÉJEUNER EST-IL ÉQUILIBRÉ ?", f"{_a} top: 118px; font-size: 50px;", 0.04, white=True, out=1.0))
_add(9, big("s10", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 17.75, out=19.4))

PUNCH = [(0.37, 1.05), (3.09, 1.05), (5.01, 1.05), (7.74, 1.05), (12.03, 1.05), (15.16, 1.06), (17.72, 1.08), (21.57, 1.06),
         (27.34, 1.06), (28.32, 1.06), (33.84, 1.05), (39.46, 1.05), (44.36, 1.06), (50.33, 1.06), (59.07, 1.05), (64.78, 1.05)]
SHAKE = [17.72, 28.32]
POSES = [(0.20, "fatigue"), (2.70, "curieux"), (7.70, "choc"), (13.65, "sceptique"), (17.50, "trois"), (21.60, "un"), (26.25, "nutrition"),
         (32.90, "deux"), (38.95, "explique"), (42.95, "trois"), (50.25, "pointe"), (54.10, "pouce"), (59.10, "pouce"), (64.60, "app")]
KW = {"midi", "ordinateur", "messages", "mails", "déjeuner", "équilibré", "astuces", "protéines", "légumes", "féculents", "riz", "œufs",
      "dîner", "lendemain", "pause", "écran", "manger", "habitudes", "premièrement", "deuxièmement", "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "temps"}
CHAPTERS = [0.0, 21.57, 32.88, 42.91]
