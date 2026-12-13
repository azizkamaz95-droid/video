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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#FF3D81")}</g></g>' for i in range(n))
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
A = "#FF3D81"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#FF3D81"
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
    ("s1", None, [('LE MATIN', 0.53)]),
    ("s2", 'whip', [('BOUTEILLE PLEINE', 1.14)]),
    ("s3", 'zoom', [('TU TRAVAILLES', 2.1)]),
    ("s4", 'flash', [('RENDEZ-VOUS', 3.17)]),
    ("s5", 'whip', [('TU COURS', 4.02)]),
    ("s6", 'zoom', [('17 HEURES', 5.02)]),
    ("s7", 'flash', [('PRESQUE PAS TOUCHÉ', 6.84)]),
    ("s8", 'whip', [('BOIRAS PLUS', 9.15)]),
    ("s9", 'zoom', [('CE SOIR', 10.04)]),
    ("s10", 'flash', [('LE PROBLÈME', 11.27)]),
    ("s11", 'whip', [('OUBLIÉ', 12.94)]),
    ("s12", 'zoom', [("L'HYDRATATION", 13.71)]),
    ("s13", 'flash', [('3 ASTUCES', 15.89)]),
    ("s14", 'whip', [("1. L'EAU", 18.45)]),
    ("s15", 'zoom', [('TES HABITUDES', 20.15)]),
    ("s16", 'flash', [('AU RÉVEIL', 22.14)]),
    ("s17", 'whip', [('DÉBUT DE JOURNÉE', 23.45)]),
    ("s18", 'zoom', [('CHAQUE REPAS', 25.62)]),
    ("s19", 'flash', [('2. TA BOUTEILLE', 27.99)]),
    ("s20", 'whip', [('CHAMP DE VISION', 29.28)]),
    ("s21", 'zoom', [('DANS TON SAC', 30.96)]),
    ("s22", 'flash', [('UN TIROIR ?', 31.76), ('OUBLIÉE', 33.76)]),
    ("s23", 'whip', [('3. RÉGULIER', 36.1)]),
    ("s24", 'zoom', [('PETITES QUANTITÉS', 37.06)]),
    ("s25", 'flash', [('SANS ATTENDRE', 38.68), ('LA SOIF', 39.47)]),
    ("s26", 'whip', [('TES URINES', 41.73)]),
    ("s27", 'zoom', [('JAUNE PÂLE', 43.0), ('BON REPÈRE', 44.21)]),
    ("s28", 'flash', [('RETIENS BIEN', 46.05)]),
    ("s29", 'whip', [('PAS 1 LITRE', 48.38), ("D'UN COUP", 48.86)]),
    ("s30", 'zoom', [('LE SOIR', 49.42), ('COMPENSER', 49.99)]),
    ("s31", 'flash', [('LA RÉGULARITÉ', 52.8)]),
    ("s32", 'whip', [('ABONNE-TOI', 54.35), ('TON CORPS', 56.36)]),
    ("s33", 'zoom', [('ALLEZ, CIAO !', 58.7)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:33]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s34", "s34", 59.74, D, "whip", *acc(
    ('<div id="s34-end"><img id="s34-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s34-name">CaliBodi</div>'
     '<div class="lab" id="s34-url">calibodi.com</div><div class="tag" id="s34-st">Play Store · App Store</div></div>',
     "#s34-end { position: absolute; inset: 0; }"
     "#s34-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s34-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s34-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s34-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s34-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(59.94));'
     'tl.fromTo("#s34-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(60.29));'
     'tl.fromTo("#s34-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(60.55));'
     'tl.fromTo("#s34-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(61.24));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "TU BOIS ASSEZ D'EAU ?", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.0))
_add(12, big("s13", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 15.9, out=17.4))
_add(5, big("s6", "dix", "17 h", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 5.05, out=5.9))

PUNCH = [(0.53, 1.05), (3.17, 1.05), (5.02, 1.07), (6.84, 1.05), (10.04, 1.06), (13.71, 1.05), (15.89, 1.08), (18.45, 1.06),
         (22.14, 1.05), (27.99, 1.06), (36.10, 1.05), (41.73, 1.06), (43.00, 1.06), (48.38, 1.07), (52.80, 1.05), (59.94, 1.05)]
SHAKE = [5.02, 15.89]
POSES = [(0.20, "fatigue"), (2.05, "curieux"), (4.95, "choc"), (8.40, "sceptique"), (11.10, "pointe"), (15.10, "trois"), (18.50, "un"),
         (26.90, "deux"), (34.80, "trois"), (40.40, "nutrition"), (46.00, "explique"), (51.70, "pouce"), (54.40, "pouce"), (59.80, "app")]
KW = {"bouteille", "eau", "pleine", "heures", "soir", "hydratation", "astuces", "verre", "réveil", "repas", "sac", "tiroir", "soif", "urines", "jaune",
      "pâle", "litre", "régularité", "premièrement", "deuxièmement", "troisièmement", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "habitudes", "corps"}
CHAPTERS = [0.0, 18.45, 26.87, 33.76]
