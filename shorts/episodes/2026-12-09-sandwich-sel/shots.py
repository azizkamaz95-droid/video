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
    ("s1", None, [('IL EST MIDI', 0.19), ('20 MINUTES', 1.46)]),
    ("s2", 'whip', [('POUR MANGER', 2.02), ('TU COURS', 2.82)]),
    ("s3", 'zoom', [('DEUX RENDEZ-VOUS', 3.42)]),
    ("s4", 'flash', [('UN SANDWICH', 4.75), ('TRIANGLE', 5.39)]),
    ("s5", 'whip', [('AU SUPERMARCHÉ', 5.87)]),
    ("s6", 'zoom', [('PAS IDÉAL ?', 7.64)]),
    ("s7", 'flash', [('UN PETIT SANDWICH', 9.24)]),
    ("s8", 'whip', [('RIEN DE GRAVE', 10.6)]),
    ("s9", 'zoom', [('UN DÉTAIL', 12.32), ('JAMAIS VU', 13.41)]),
    ("s10", 'flash', [('LE SEL', 15.26)]),
    ("s11", 'whip', [('LE PAIN', 16.38)]),
    ("s12", 'zoom', [('LE FROMAGE', 17.26)]),
    ("s13", 'flash', [('LE JAMBON', 18.22)]),
    ("s14", 'whip', [('LES SAUCES', 19.14)]),
    ("s15", 'zoom', [('ÇA FAIT GRIMPER', 20.31), ('LE SEL', 21.99)]),
    ("s16", 'flash', [('DANS TON REPAS', 22.31)]),
    ("s17", 'whip', [('LE PIÈGE', 23.76)]),
    ("s18", 'zoom', [('PAS AU GOÛT', 25.44)]),
    ("s19", 'flash', [('UN REPÈRE', 27.48)]),
    ("s20", 'whip', [('MANGER BOUGER', 28.89)]),
    ("s21", 'zoom', [('1/3 DE SANDWICH', 30.53), ('= 1 G DE SEL', 32.12)]),
    ("s22", 'flash', [('POUR UN ADULTE', 33.95)]),
    ("s23", 'whip', [('LA LIMITE', 35.04)]),
    ("s24", 'zoom', [('5 G MAXIMUM', 36.55), ('PAR JOUR', 37.16)]),
    ("s25", 'flash', [('LA PROCHAINE FOIS', 39.25)]),
    ("s26", 'whip', [('TON DÉJEUNER', 40.29)]),
    ("s27", 'zoom', [('3 CHOSES', 41.34)]),
    ("s28", 'flash', [("1. LIS L'ÉTIQUETTE", 43.54), ('LE SEL', 44.55)]),
    ("s29", 'whip', [('POUR 100 G', 46.07), ('COMPARE 2 SANDWICHS', 47.04)]),
    ("s30", 'zoom', [('2. ÉVITE', 49.94)]),
    ("s31", 'flash', [('SANDWICH TRÈS SALÉ', 50.84)]),
    ("s32", 'whip', [('+ CHIPS', 52.18)]),
    ("s33", 'zoom', [('+ BISCUITS APÉRO', 53.23)]),
    ("s34", 'flash', [('3. AJOUTE', 55.4)]),
    ("s35", 'whip', [('UN FRUIT', 55.79)]),
    ("s36", 'zoom', [("DE L'EAU", 56.53)]),
    ("s37", 'flash', [('PAS DE SODA', 57.27)]),
    ("s38", 'whip', [('RETIENS BIEN', 58.39), ("PAS BESOIN D'ARRÊTER", 59.88)]),
    ("s39", 'zoom', [('TU TRAVAILLES', 61.44), ('PEU DE TEMPS', 62.37)]),
    ("s40", 'flash', [('MIEUX LES CHOISIR', 64.89)]),
    ("s41", 'whip', [('ABONNE-TOI', 66.4), ('MIEUX MANGER', 67.54), ('JOURNÉE CHARGÉE', 69.03)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:41]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s42", "s42", 70.70, D, "whip", *acc(
    ('<div id="s42-end"><img id="s42-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s42-name">CaliBodi</div>'
     '<div class="lab" id="s42-url">calibodi.com</div><div class="tag" id="s42-st">Play Store · App Store</div></div>',
     "#s42-end { position: absolute; inset: 0; }"
     "#s42-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s42-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s42-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s42-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s42-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(70.90));'
     'tl.fromTo("#s42-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(71.25));'
     'tl.fromTo("#s42-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(71.51));'
     'tl.fromTo("#s42-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(72.20));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "LE PIÈGE DU SANDWICH", f"{_a} top: 118px; font-size: 58px;", 0.04, white=True, out=1.9))
_add(9, big("s10", "sel", "SEL", f"{_a} top: 1250px; font-size: 330px; color: {A}; {SH}", 15.30, out=16.2))
_add(23, big("s24", "cinq", "5 g", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 36.60, out=38.4))
_add(20, big("s21", "un", "1 g", f"{_a} top: 1250px; font-size: 260px; color: {A}; {SH}", 32.15, out=32.6))
_add(26, big("s27", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 41.55, out=42.5))
_add(19, sources("s20", "Manger Bouger", 28.9))

PUNCH = [(0.19, 1.05), (2.02, 1.05), (5.87, 1.05), (15.26, 1.09), (21.99, 1.07), (23.76, 1.06), (32.19, 1.07), (36.76, 1.08),
         (41.53, 1.06), (47.52, 1.06), (53.23, 1.05), (57.27, 1.06), (66.40, 1.05), (70.96, 1.05)]
SHAKE = [15.26, 23.76]
POSES = [(0.20, "fatigue"), (4.35, "curieux"), (7.15, "sceptique"), (11.95, "choc"), (14.15, "pointe"), (23.55, "non"),
         (26.95, "explique"), (30.45, "nutrition"), (36.45, "pointe"), (38.55, "explique"), (41.25, "trois"), (42.55, "un"),
         (48.85, "deux"), (54.45, "trois"), (58.35, "pouce"), (63.55, "explique"), (66.35, "pouce"), (70.75, "app")]
KW = {"midi", "minutes", "sandwich", "sandwichs", "supermarché", "sel", "piège", "gramme", "grammes", "cinq", "trois", "étiquette",
      "chips", "fruit", "eau", "soda", "abonne-toi", "manger", "salé", "calibodi", "calibodicom", "calibodi.com", "détail", "repère"}
CHAPTERS = [0.0, 42.54, 48.88, 54.50]
