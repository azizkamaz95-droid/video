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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#35C7FF")}</g></g>' for i in range(n))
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
A = "#35C7FF"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#35C7FF"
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
    ("s1", None, [('IMAGINE', 0.19)]),
    ("s2", 'whip', [('AU TRAVAIL', 1.48)]),
    ("s3", 'zoom', [('PETIT-DÉJEUNER', 2.83), ('EXPRESS', 3.39)]),
    ("s4", 'flash', [('À 10 H', 4.51)]),
    ("s5", 'whip', [('SUPERMARCHÉ', 5.72)]),
    ("s6", 'zoom', [('OU BOULANGERIE', 6.6)]),
    ("s7", 'flash', [("JUS D'ORANGE", 7.41)]),
    ("s8", 'whip', [('THÉ GLACÉ', 8.29)]),
    ("s9", 'zoom', [("C'EST MIEUX", 10.17)]),
    ("s10", 'flash', [("QU'UN SODA", 10.62)]),
    ("s11", 'whip', [('MAIS ATTENTION', 11.81)]),
    ("s12", 'zoom', [('PEUT-ÊTRE UNE ERREUR', 12.95)]),
    ("s13", 'flash', [('JUS DE FRUITS', 14.8), ('100 %', 15.28)]),
    ("s14", 'whip', [('PUR JUS', 15.92)]),
    ("s15", 'zoom', [('SANS SUCRE AJOUTÉ', 17.0)]),
    ("s16", 'flash', [('SUCRES LIBRES', 18.33)]),
    ("s17", 'whip', [('UN FRUIT ENTIER', 20.12)]),
    ("s18", 'zoom', [('TRÈS PEU', 21.71), ('DE FIBRES', 22.19)]),
    ("s19", 'flash', [('RASSASIE MOINS', 22.7)]),
    ("s20", 'whip', [('3 ASTUCES', 24.36)]),
    ("s21", 'zoom', [('1. REMPLACE', 26.13)]),
    ("s22", 'flash', [('BOISSONS SUCRÉES', 28.45)]),
    ("s23", 'whip', [("PAR DE L'EAU", 29.4)]),
    ("s24", 'zoom', [('RONDELLES DE CITRON', 31.06)]),
    ("s25", 'flash', [('OU DE LA MENTHE', 32.04)]),
    ("s26", 'whip', [('2. FRUITS', 33.27), ('ENVIE DE FRUITS', 34.49)]),
    ("s27", 'zoom', [('UNE POMME', 36.08)]),
    ("s28", 'flash', [('UNE ORANGE', 36.82)]),
    ("s29", 'whip', [('UNE BANANE ENTIÈRE', 37.69)]),
    ("s30", 'zoom', [('PAS UN GRAND VERRE', 38.89), ('DE JUS', 39.61)]),
    ("s31", 'flash', [('3. REGARDE', 40.42)]),
    ("s32", 'whip', [('LES ÉTIQUETTES', 41.96)]),
    ("s33", 'zoom', [('COMPARE LES SUCRES', 43.47)]),
    ("s34", 'flash', [('POUR 100 ML', 44.17)]),
    ("s35", 'whip', [('THÉS GLACÉS', 45.72)]),
    ("s36", 'zoom', [('NECTARS', 46.55)]),
    ("s37", 'flash', [('BOISSONS AUX FRUITS', 47.4)]),
    ("s38", 'whip', [('RETIENS BIEN', 48.85)]),
    ("s39", 'zoom', [('BOIRE DES FRUITS', 50.05)]),
    ("s40", 'flash', [('PAS FORCÉMENT', 52.54)]),
    ("s41", 'whip', [('PEU SUCRÉ ?', 53.9)]),
    ("s42", 'zoom', [('PRENDS SOIN', 55.06), ('DE TOI', 55.44)]),
    ("s43", 'flash', [('PETITS CHOIX', 56.57), ('DU QUOTIDIEN', 57.21)]),
    ("s44", 'whip', [('ABONNE-TOI', 58.44), ('CONSEILS SIMPLES', 59.23)]),
    ("s45", 'zoom', [('CHANGE TES HABITUDES', 60.95)]),
    ("s46", 'flash', [('ALLEZ, CIAO !', 62.14)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:46]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s47", "s47", 63.01, D, "whip", *acc(
    ('<div id="s47-end"><img id="s47-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s47-name">CaliBodi</div>'
     '<div class="lab" id="s47-url">calibodi.com</div><div class="tag" id="s47-st">Play Store · App Store</div></div>',
     "#s47-end { position: absolute; inset: 0; }"
     "#s47-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s47-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s47-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s47-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s47-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(63.21));'
     'tl.fromTo("#s47-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(63.56));'
     'tl.fromTo("#s47-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(63.82));'
     'tl.fromTo("#s47-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(64.51));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "LE PIÈGE DU JUS DE FRUITS", f"{_a} top: 118px; font-size: 54px;", 0.04, white=True, out=1.3))
_add(12, big("s13", "cent", "100 %", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 15.30, out=15.9))
_add(19, big("s20", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 24.68, out=26.0))

PUNCH = [(0.19, 1.05), (4.51, 1.06), (7.41, 1.05), (10.62, 1.07), (14.80, 1.06), (15.30, 1.09), (18.33, 1.07), (22.19, 1.06),
         (24.36, 1.06), (26.13, 1.05), (33.27, 1.05), (40.42, 1.05), (44.17, 1.06), (48.85, 1.06), (58.44, 1.05), (63.21, 1.05)]
SHAKE = [15.30, 24.68]
POSES = [(0.20, "fatigue"), (4.30, "curieux"), (7.30, "pointe"), (9.45, "sceptique"), (11.70, "choc"), (14.45, "explique"),
         (17.80, "non"), (19.40, "pointe"), (24.15, "trois"), (26.15, "un"), (33.30, "deux"), (40.45, "trois"), (43.40, "nutrition"),
         (48.80, "explique"), (54.90, "pouce"), (58.45, "pointe"), (62.00, "pouce"), (63.05, "app")]
KW = {"jus", "orange", "soda", "sucre", "sucres", "libres", "fruit", "fruits", "fibres", "eau", "citron", "menthe", "pomme", "banane",
      "étiquettes", "millilitres", "nectars", "glacé", "glacés", "erreur", "trois", "astuces", "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "thé", "100"}
CHAPTERS = [0.0, 26.13, 33.27, 40.42]
