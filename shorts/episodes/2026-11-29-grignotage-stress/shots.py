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
    ("s1", None, [("TU GRIGNOTES", 0.34), ("DÈS QUE", 0.82), ("TU ES STRESSÉ ?", 1.06)]),
    ("s2", "whip", [("TU VIENS", 2.02), ("DE MANGER", 2.30)]),
    ("s3", "zoom", [("ENVIE", 3.65), ("DE CHOCOLAT", 3.95), ("OU BISCUITS ?", 4.51)]),
    ("s4", "flash", [("ET APRÈS", 5.56), ("TU CULPABILISES", 6.04), ("TU MANQUES", 7.34), ("DE VOLONTÉ ?", 7.80)]),
    ("s5", "whip", [("ATTENDS", 9.03), ("LE PROBLÈME", 10.05), ("N'EST PEUT-ÊTRE PAS", 10.47), ("CELUI QUE TU CROIS", 11.18)]),
    ("s6", "zoom", [("PARFOIS", 12.62), ("PAS VRAIMENT", 13.12), ("FAIM", 13.75)]),
    ("s7", "flash", [("TU CHERCHES", 14.58), ("À FAIRE REDESCENDRE", 15.21), ("LA PRESSION", 15.95)]),
    ("s8", "whip", [("MANGER", 16.91), ("PETIT MOMENT", 17.76), ("DE RÉCONFORT", 18.25)]),
    ("s9", "zoom", [("LA PROCHAINE FOIS", 20.57), ("ESSAIE ÇA", 21.88)]),
    ("s10", "flash", [("AVANT D'OUVRIR", 23.08), ("LE PAQUET", 23.72)]),
    ("s11", "whip", [("POSE-TOI", 24.67), ("UNE QUESTION", 25.17), ("J'AI FAIM ?", 26.63), ("BESOIN DE SOUFFLER ?", 27.88)]),
    ("s12", "zoom", [("STRESSÉ", 29.73), ("5 MINUTES", 30.45), ("POUR TOI", 31.33)]),
    ("s13", "flash", [("UN VERRE D'EAU", 32.29)]),
    ("s14", "whip", [("MARCHE UN PEU", 33.34)]),
    ("s15", "zoom", [("RESPIRE", 34.46), ("TRANQUILLEMENT", 34.86), ("ÉLOIGNE-TOI", 35.60), ("DE LA PRESSION", 36.39)]),
    ("s16", "flash", [("SI TU AS FAIM", 38.02), ("MANGE", 39.27), ("QUELQUE CHOSE", 39.52)]),
    ("s17", "whip", [("PAS BESOIN", 40.75), ("DE TE PUNIR", 41.44), ("NI D'INTERDIRE", 41.88), ("CE QUE TU AIMES", 42.65)]),
    ("s18", "zoom", [("LE BUT", 44.41), ("CE N'EST PAS", 45.13), ("JAMAIS GRIGNOTER", 45.69)]),
    ("s19", "flash", [("COMPRENDRE", 47.46), ("CE QUI DÉCLENCHE", 47.94), ("TES ENVIES", 48.66), ("MIEUX LES GÉRER", 49.58)]),
    ("s20", "whip", [("PRENDRE SOIN", 51.55), ("DE TOI", 52.15), ("PAS TE BATTRE", 53.16), ("CONTRE TOI-MÊME", 53.80)]),
    ("s21", "zoom", [("D'AUTRES ASTUCES", 55.66), ("SIMPLES", 56.31), ("TON CORPS", 57.52), ("TA SANTÉ", 58.08)]),
    ("s22", "flash", [("ABONNE-TOI", 59.15), ("ON AVANCE", 60.20), ("ENSEMBLE", 60.60), ("UN PETIT PAS", 61.17)]),
]
import json as _j
_S = _j.load(open(os.path.join(EP, "source/shotplan.json")))
BOUNDS = [(a, b) for sid, src, a, b, ss in _S][:22]
SHOTS = [(sid, sid, a, b, tr, *mk(sid, items, b)) for (sid, tr, items), (a, b) in zip(PLAN, BOUNDS)]
SHOTS.append(("s23", "s23", 62.60, D, "whip", *acc(
    ('<div id="s23-end"><img id="s23-logo" src="assets/brand/icon-512.png" alt="CaliBodi" /><div class="big" id="s23-name">CaliBodi</div>'
     '<div class="lab" id="s23-url">calibodi.com</div><div class="tag" id="s23-st">Play Store · App Store</div></div>',
     "#s23-end { position: absolute; inset: 0; }"
     "#s23-logo { position: absolute; left: 400px; top: 300px; width: 280px; height: 280px; border-radius: 62px; box-shadow: 0 20px 50px rgba(0,0,0,.5); }"
     "#s23-name { left: 0; width: 1080px; top: 620px; text-align: center; font-size: 150px; color: #fff; text-shadow: 0 16px 50px rgba(0,0,0,.7); }"
     "#s23-url { left: 230px; top: 790px; font-size: 100px; }"
     "#s23-st { left: 0; width: 1080px; top: 925px; text-align: center; font-size: 56px; color: #fff; }",
     'tl.fromTo("#s23-logo",{scale:0,rotation:-40},{scale:1,rotation:0,duration:.45,ease:"back.out(2.6)"},at(62.70));'
     'tl.fromTo("#s23-name",{scale:2.4,opacity:0},{scale:1,opacity:1,duration:.26,ease:"power4.out"},at(63.05));'
     'tl.fromTo("#s23-url",{scale:2.4,opacity:0,rotation:-6},{scale:1,opacity:1,rotation:-3,duration:.24,ease:"power4.out"},at(63.45));'
     'tl.fromTo("#s23-st",{y:40,opacity:0},{y:0,opacity:1,duration:.3,ease:"back.out(2)"},at(64.10));'))))
PUNCH = [(0.34, 1.06), (1.14, 1.07), (3.95, 1.07), (6.04, 1.06), (7.80, 1.07), (10.13, 1.06), (13.75, 1.07), (15.95, 1.07),
         (18.36, 1.06), (21.88, 1.07), (26.76, 1.06), (30.69, 1.07), (32.78, 1.06), (34.86, 1.06), (39.27, 1.07), (41.52, 1.06),
         (45.85, 1.07), (47.46, 1.06), (49.87, 1.06), (52.27, 1.06), (58.24, 1.06), (60.60, 1.06), (63.05, 1.05)]
SHAKE = [7.80, 45.69]
POSES = [(0.20, "curieux"), (2.05, "sceptique"), (3.60, "nutrition"), (5.55, "non"), (9.05, "explique"), (12.60, "curieux"),
         (14.50, "explique"), (17.00, "pouce"), (19.75, "pointe"), (23.00, "explique"), (24.65, "curieux"), (29.30, "pouce"),
         (32.25, "nutrition"), (34.40, "pouce"), (38.05, "nutrition"), (40.65, "non"), (44.35, "explique"), (47.25, "explique"),
         (50.85, "pouce"), (55.25, "pointe"), (59.05, "pouce"), (62.70, "app")]
KW = {"grignotes", "stressé", "chocolat", "biscuits", "culpabilises", "volonté", "problème", "faim", "pression", "réconfort",
      "essaie", "paquet", "question", "souffler", "cinq", "minutes", "eau", "respire", "tranquillement", "éloigne-toi",
      "mange", "punir", "interdire", "aliments", "but", "grignoter", "comprendre", "envies", "gérer", "soin", "toi-même",
      "astuces", "corps", "santé", "abonne-toi", "ensemble", "pas", "calibodi", "calibodicom", "calibodi.com"}
CHAPTERS = [0.0, 19.54, 44.29]
