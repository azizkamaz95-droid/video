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


exec(open(os.path.join(EP, 'mg.py')).read())
PLAN = [
    ("s1", None, 'abs1', []),
    ("s2", 'whip', 'abs3', [('TES ABDOS', 2.27), ('PAS PLUS GROS ?', 3.3)]),
    ("s3", 'zoom', 'band', [('POURQUOI ?', 5.38)]),
    ("s4", 'flash', 'mg:muscles', []),
    ("s5", 'whip', 'mg:progress', []),
    ("s6", 'zoom', 'mg:reps', []),
    ("s7", 'flash', 'mg:split', []),
    ("s8", 'whip', 'mg:torso1', []),
    ("s9", 'zoom', 'mg:torso2', []),
    ("s10", 'flash', 'plank2', [('STABILISATION', 40.8), ('CONTRE LE MOUVEMENT', 42.59), ('BASSIN · COLONNE', 44.24)]),
    ("s11", 'whip', 'hang', [('3 CHANGEMENTS', 46.57)]),
    ("s12", 'zoom', 'wheel', [('1. SÉRIES DURES', 48.97), ('CONTRÔLÉES', 52.02)]),
    ("s13", 'flash', 'hang2', [('2. + DE RÉSISTANCE', 54.12), ('VARIANTE PLUS DURE', 56.34)]),
    ("s14", 'whip', 'crunch', [('3. PAS QUE', 58.11), ('LE GAINAGE', 59.65)]),
    ("s15", 'zoom', 'plank', [('FLEXION', 61.23), ('ROTATION', 61.88), ('STABILISATION', 62.39)]),
    ("s16", 'flash', 'mg:mg500', []),
    ("s17", 'whip', 'mg:stimulus', []),
    ("s18", 'zoom', 'abs2', [('COMME LES AUTRES', 69.48), ('MUSCLES', 70.54)]),
    ("s19", 'flash', 'leg', [('ABONNE-TOI', 71.76), ('TON CORPS', 74.39)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:19]
SHOTS = []
for (sid, tr, key, items), (a, b) in zip(PLAN, BOUNDS):
    if key.startswith('mg:'):
        SHOTS.append((sid, 'mg', a, b, tr, *MGS[key[3:]](sid, a, b)))
    else:
        SHOTS.append((sid, sid, a, b, tr, *mk(sid, items, b)))
SHOTS.append(("s20", "s20", 75.89, D, "whip", *acc(
    ('<div id="s20-end"><img id="s20-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s20-name">CaliBodi</div>'
     '<div class="lab" id="s20-url">calibodi.com</div><div class="tag" id="s20-st">Play Store · App Store</div></div>',
     "#s20-end { position: absolute; inset: 0; }"
     "#s20-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s20-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s20-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s20-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s20-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(76.09));'
     'tl.fromTo("#s20-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(76.44));'
     'tl.fromTo("#s20-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(76.70));'
     'tl.fromTo("#s20-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(77.39));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_cnt = ('<div class="big" id="s1-n">0</div>', "#s1-n { left: 0; width: 1080px; text-align: center; top: 190px; font-size: 460px; color: #35C7FF; text-shadow: 0 20px 70px rgba(0,0,0,.7); }",
        'const _c1={v:0};tl.fromTo("#s1-n",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.25,ease:"power4.out"},at(0.42));'
        'tl.to(_c1,{v:100,duration:.7,ease:"power2.out",onUpdate:()=>{document.getElementById("s1-n").textContent=Math.round(_c1.v);}},at(0.45));')
_add(0, _cnt, lab("s1", "hook", "ABDOS PAR JOUR", "left: 0; width: 1080px; text-align: center; top: 700px; font-size: 90px;", 0.75, white=True))
_add(10, big("s11", "tr", "3", f"{C} top: 360px; font-size: 520px; color: {A}; {SH}", 46.33, out=47.9))
PUNCH = [(0.45, 1.07), (2.27, 1.05), (3.30, 1.06), (6.68, 1.05), (10.69, 1.05), (17.40, 1.06), (21.25, 1.07), (24.37, 1.05), (29.90, 1.05),
         (35.44, 1.05), (40.80, 1.06), (46.33, 1.08), (48.97, 1.05), (54.12, 1.05), (61.23, 1.05), (65.25, 1.07), (67.97, 1.06), (76.09, 1.05)]
SHAKE = [21.25, 65.9]
POSES = [(0.20, "abdos"), (2.30, "sceptique"), (5.20, "curieux"), (6.50, "explique"), (16.90, "non"), (22.70, "pointe"), (29.20, "abdos"),
         (39.50, "explique"), (46.10, "trois"), (48.00, "un"), (53.30, "deux"), (58.10, "trois"), (63.80, "choc"), (66.70, "pouce"),
         (71.80, "pouce"), (75.90, "app")]
KW = {"abdos", "abdominaux", "développés", "muscles", "pectoraux", "quadriceps", "hypertrophie", "tension", "mécanique", "difficulté",
      "répétitions", "100", "500", "même", "mouvement", "progression", "développer", "stabilisation", "grand", "droit", "tablettes",
      "obliques", "rotation", "flexion", "latérale", "bassin", "colonne", "trois", "changements", "premièrement", "deuxièmement",
      "troisièmement", "séries", "difficiles", "contrôlées", "résistance", "variante", "gainage", "stimulus", "entraînement", "abonne-toi",
      "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 22.62, 46.01, 63.80]
