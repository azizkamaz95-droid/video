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
                f'<g class="ih" id="{sid}-h{i}" opacity="0">{shape("#FF4D4D")}</g></g>' for i in range(n))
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
A = "#FF4D4D"


def T(sid, name, text, top, size, t, out=None):
    return tag(sid, name, text, f"{C} top: {top}px; font-size: {size}px; color: #fff;", t, out)


def L(sid, name, text, left, top, size, t, white=False, out=None):
    return lab(sid, name, text, f"left: {left}px; top: {top}px; font-size: {size}px;", t, white=white, out=out)


A = "#FF4D4D"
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
    ("s1", None, [('TU OUVRES TIKTOK', 0.58)]),
    ("s2", 'whip', [('OU INSTAGRAM', 1.07)]),
    ("s3", 'zoom', [("QUELQU'UN", 2.42)]),
    ("s4", 'flash', [('PERDU 15 KILOS', 3.39)]),
    ("s5", 'whip', [('DES ABDOS', 5.01)]),
    ("s6", 'zoom', [('DISCIPLINE INCROYABLE', 6.2)]),
    ("s7", 'flash', [('ET TOI', 8.12)]),
    ("s8", 'whip', [('TON REFLET', 9.73)]),
    ("s9", 'zoom', [('POURQUOI', 11.25), ('PAS AUSSI VITE', 12.31)]),
    ("s10", 'flash', [('TU OUBLIES', 14.32)]),
    ("s11", 'whip', [('TES JOURNÉES ENTIÈRES', 15.91)]),
    ("s12", 'zoom', [('MEILLEURS MOMENTS', 17.68), ('PUBLIÉS', 19.12)]),
    ("s13", 'flash', [('CETTE COMPARAISON', 20.57)]),
    ("s14", 'whip', [('FAUSSE TA PERCEPTION', 22.49)]),
    ("s15", 'zoom', [('3 CHOSES', 25.22)]),
    ("s16", 'flash', [('1. FAIS LE TRI', 27.71), ('TES COMPTES', 28.51)]),
    ("s17", 'whip', [('PAS À LA HAUTEUR', 32.93)]),
    ("s18", 'zoom', [('MASQUE-LES', 33.97), ('DÉSABONNE-TOI', 34.62)]),
    ("s19", 'flash', [('2. ARRÊTE', 36.8), ('DE MESURER', 37.22)]),
    ("s20", 'whip', [('PHYSIQUE DES AUTRES', 39.03)]),
    ("s21", 'zoom', [("AUJOURD'HUI", 41.7), ('IL Y A UN MOIS', 42.58)]),
    ("s22", 'flash', [('3. PETITES VICTOIRES', 45.13)]),
    ("s23", 'whip', [('SÉANCE TERMINÉE', 46.5)]),
    ("s24", 'zoom', [('EXERCICE MAÎTRISÉ', 48.18)]),
    ("s25", 'flash', [('HABITUDE TENUE', 50.29)]),
    ("s26", 'whip', [('RAPPELLE-TOI', 52.0), ('PAS LE MÊME RÉSULTAT', 53.99)]),
    ("s27", 'zoom', [('FIER DE TON PARCOURS', 56.05)]),
    ("s28", 'flash', [('TA SEULE COMPARAISON', 57.97)]),
    ("s29", 'whip', [("LA PERSONNE D'HIER", 60.16)]),
    ("s30", 'zoom', [('TON RYTHME', 62.59), ('SANS TE COMPARER', 63.59)]),
    ("s31", 'flash', [('ALLEZ, CIAO !', 65.19)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:31]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s32", "s32", 66.06, D, "whip", *acc(
    ('<div id="s32-end"><img id="s32-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s32-name">CaliBodi</div>'
     '<div class="lab" id="s32-url">calibodi.com</div><div class="tag" id="s32-st">Play Store · App Store</div></div>',
     "#s32-end { position: absolute; inset: 0; }"
     "#s32-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s32-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s32-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s32-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s32-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(66.26));'
     'tl.fromTo("#s32-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(66.61));'
     'tl.fromTo("#s32-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(66.87));'
     'tl.fromTo("#s32-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(67.56));'))))

def _add(k, *parts):
    a = acc(*parts)
    s = SHOTS[k]
    SHOTS[k] = s[:5] + (s[5] + a[0], s[6] + a[1], s[7] + a[2])


_a = "left: 0; width: 1080px; text-align: center;"
_add(0, lab("s1", "hook", "ARRÊTE DE TE COMPARER", f"{_a} top: 118px; font-size: 56px;", 0.04, white=True, out=1.0))
_add(14, big("s15", "tr", "3", f"{_a} top: 1250px; font-size: 420px; color: {A}; {SH}", 25.25, out=26.5))
_add(3, big("s4", "kg", "15 kg", f"{_a} top: 1250px; font-size: 300px; color: {A}; {SH}", 3.4, out=4.3))

PUNCH = [(0.58, 1.06), (2.42, 1.05), (3.39, 1.06), (5.01, 1.07), (6.20, 1.05), (8.12, 1.05), (11.25, 1.05), (14.32, 1.06),
         (17.68, 1.06), (22.49, 1.06), (25.22, 1.08), (27.71, 1.05), (36.80, 1.05), (45.13, 1.06), (57.97, 1.06), (66.26, 1.05)]
SHAKE = [5.01, 25.22]
POSES = [(0.20, "curieux"), (4.40, "choc"), (8.10, "sceptique"), (13.60, "pointe"), (15.15, "explique"), (20.40, "non"), (24.80, "trois"),
         (26.70, "un"), (36.00, "deux"), (43.90, "trois"), (51.99, "pouce"), (57.45, "explique"), (61.40, "pouce"), (66.20, "app")]
KW = {"tiktok", "instagram", "kilos", "abdos", "discipline", "reflet", "compares", "comparaison", "perception", "progrès", "comptes", "désabonne-toi",
      "masque-les", "physique", "victoires", "séance", "habitude", "fier", "parcours", "hier", "rythme", "premièrement", "deuxièmement", "troisièmement",
      "abonne-toi", "calibodi", "calibodicom", "calibodi.com", "autres"}
CHAPTERS = [0.0, 26.67, 35.98, 43.85]
