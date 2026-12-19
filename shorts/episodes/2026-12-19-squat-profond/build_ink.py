#!/usr/bin/env python3
"""Format « encre » : images fixes du personnage CaliBodi sur fond noir + motion design minimal + voix.
Pas de musique, pas de Calix : voix, sous-titres, cartons de chapitre, quelques bruitages de transition.
Écrit index.html et compositions/*. Les temps sont calés sur assets/voice/words.json (recherche de mots)."""
import json, os, re, unicodedata

EP = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
words = json.load(open(os.path.join(EP, "assets/voice/words.json")))
WL = words["words"]
D = round(words["duration"] + 0.6, 2)
FONTS = open(os.path.join(EP, "assets/style/fonts-inline.css")).read().strip()
Y, O, BL, RD = "#F9AD01", "#ED7417", "#3A92FF", "#E13334"


def r(x):
    return round(x, 3)


def norm(w):
    return re.sub(r"[^\w'’-]", "", unicodedata.normalize("NFC", w.lower()))


NW = [norm(w["word"]) for w in WL]


def tw(seq, after=0.0, nth=0):
    """start time of the word sequence `seq` (space separated) after time `after`"""
    q = [norm(x) for x in seq.split()]
    hits = [WL[i]["start"] for i in range(len(WL) - len(q) + 1) if NW[i:i + len(q)] == q and WL[i]["start"] >= after - 1e-6]
    if len(hits) <= nth:
        raise SystemExit(f"mot introuvable : {seq!r} après {after}")
    return hits[nth]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def sub(cid, dur, style, body, js):
    return f"""<!doctype html>
<html lang="fr">
  <head><meta charset="UTF-8" /></head>
  <body>
    <template>
      <style>
{FONTS}
        #root {{ position: absolute; inset: 0; overflow: hidden; }}
{style}
      </style>
      <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{r(dur)}">
{body}
      </div>
      <script>
        (function () {{
          const build = () => {{
            const tl = gsap.timeline({{ paused: true }});
{js}
            window.__timelines["{cid}"] = tl;
          }};
          document.fonts.ready.then(build);
        }})();
      </script>
    </template>
  </body>
</html>
"""


BASE_CSS = """
.shot { position: absolute; inset: 0; overflow: hidden; background: #000; }
.kb { position: absolute; inset: 0; }
.pose { position: absolute; left: 40px; width: 1000px; top: 250px; height: 980px; object-fit: contain; opacity: 0; }
.t { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 900; color: #fff;
     text-transform: uppercase; letter-spacing: -.02em; line-height: 1.02; opacity: 0; }
.rowc { position: absolute; left: 0; width: 1080px; text-align: center; opacity: 0; white-space: nowrap; }
.chip { display: inline-block; padding: 18px 38px 22px; border-radius: 26px; background: rgba(255,255,255,.10); border: 4px solid rgba(255,255,255,.55);
        font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 50px; line-height: 1.05; color: #fff; text-transform: uppercase; letter-spacing: -.01em; }
.chip.y { background: #F9AD01; border-color: #F9AD01; color: #111; }
.chip.r { background: #E13334; border-color: #E13334; color: #fff; }
.chip.b { background: #3A92FF; border-color: #3A92FF; color: #fff; }
.lbl { position: absolute; font-family: "Montserrat", sans-serif; font-weight: 800; color: #fff; text-transform: uppercase; opacity: 0; text-align: center; }
svg.ic { position: absolute; opacity: 0; overflow: visible; }
"""


class Scene:
    def __init__(self, sid, t0, t1):
        self.sid, self.t0, self.t1 = sid, t0, t1
        self.html, self.css, self.js, self.n = [], [], [], 0

    def nid(self, p="e"):
        self.n += 1
        return f"{self.sid}-{p}{self.n}"

    def add_js(self, s):
        self.js.append(s)

    def img(self, name, t, out=None, top=250, height=980, scale=(1.0, 1.06), flip=False):
        i = self.nid("i")
        self.html.append(f'<img class="pose" id="{i}" src="assets/pose/{name}.png" alt="" />')
        self.css.append(f"#{i} {{ top: {top}px; height: {height}px; {'transform: scaleX(-1);' if flip else ''} }}")
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:{scale[0]}}},{{opacity:1,scale:{scale[1]},duration:.3,ease:"power2.out"}},at({r(t)}));'
                    f'tl.to("#{i}",{{scale:{scale[1] + 0.05},duration:{r(max(self.t1 - t, 1))},ease:"none"}},at({r(t + 0.3)}));')
        if out:
            self.add_js(f'tl.to("#{i}",{{opacity:0,duration:.25,ease:"none",immediateRender:false}},at({r(out)}));')
        return i

    def pair(self, name, t, t_col, out=None, top=250, height=980):
        w = self.nid("w")
        a, b = f"{w}a", f"{w}b"
        self.html.append(f'<div class="pw" id="{w}"><img class="pose" id="{a}" src="assets/pose/{name}.png" alt="" /><img class="pose" id="{b}" src="assets/pose/{name}r.png" alt="" /></div>')
        self.css.append(f"#{w} {{ position: absolute; inset: 0; opacity: 0; }} #{a}, #{b} {{ top: {top}px; height: {height}px; opacity: 1; }} #{b} {{ opacity: 0; }}")
        self.add_js(f'tl.fromTo("#{w}",{{opacity:0,scale:1.0}},{{opacity:1,scale:1.06,duration:.3,ease:"power2.out"}},at({r(t)}));'
                    f'tl.to("#{w}",{{scale:1.11,duration:{r(max(self.t1 - t, 1))},ease:"none"}},at({r(t + 0.3)}));'
                    f'tl.to("#{b}",{{opacity:1,duration:.5,ease:"power1.inOut"}},at({r(t_col)}));')
        if out:
            self.add_js(f'tl.to("#{w}",{{opacity:0,duration:.25,ease:"none",immediateRender:false}},at({r(out)}));')
        return w

    def text(self, txt, t, top, size, color="#fff", out=None, stroke=False, y=None, keep=False):
        i = self.nid("t")
        self.html.append(f'<div class="t" id="{i}">{txt}</div>')
        self.css.append(f"#{i} {{ top: {top}px; font-size: {size}px; color: {color}; {'text-transform: none;' if keep else ''} }}")
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.28,ease:"power3.out"}},at({r(t)}));')
        if out:
            self.add_js(f'tl.to("#{i}",{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({r(out)}));')
        return i

    def chip(self, txt, t, top, kind="", out=None, size=50, keep=False):
        i = self.nid("c")
        self.html.append(f'<div class="rowc" id="{i}"><span class="chip {kind}" style="font-size:{size}px{';text-transform:none' if keep else ''}">{txt}</span></div>')
        self.css.append(f"#{i} {{ top: {top}px; }}")
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0,y:40,scale:.85}},{{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)"}},at({r(t)}));')
        if out:
            self.add_js(f'tl.to("#{i}",{{opacity:0,duration:.2,ease:"none",immediateRender:false}},at({r(out)}));')
        return i

    def prop(self, name, t, left, width, top=240):
        i = self.nid("p")
        self.html.append(f'<img class="pose" id="{i}" src="assets/pose/{name}.png" alt="" />')
        self.css.append(f"#{i} {{ left: {left}px; top: {top}px; width: {width}px; height: auto; }}")
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:.5,y:30}},{{opacity:1,scale:1,y:0,duration:.35,ease:"back.out(2)"}},at({r(t)}));')
        return i

    def raw(self, html, css, js=""):
        self.html.append(html)
        self.css.append(css)
        if js:
            self.add_js(js)

    def build(self, k, last=False):
        start = max(0, self.t0 - 0.1)
        end = D if last else min(D, self.t1 + 0.1)
        dur = end - start
        js = [f"const at=(t)=>+Math.max(0,t-{r(start)}).toFixed(3);"]
        if k > 0:
            js.append(f'tl.fromTo("#{self.sid}",{{opacity:0}},{{opacity:1,duration:.18,ease:"none"}},0);')
        if not last:
            js.append(f'tl.fromTo("#{self.sid}",{{opacity:1}},{{opacity:0,duration:.14,ease:"none",immediateRender:false}},{r(dur - 0.14)});')
        js += self.js
        body = f'        <div class="shot" id="{self.sid}">' + "".join(self.html) + "</div>"
        css = BASE_CSS + "\n".join(self.css)
        return start, dur, sub(self.sid, dur, css, body, "\n".join("            " + j for j in js))


# ------------------------------------------------------------------ repères de temps
T = {}
T["hook2"] = tw("et pourtant") - 0.2
T["force"] = tw("ce n'est pas") - 0.25
T["road"] = tw("dans cette vidéo") - 0.3
T["matos"] = tw("le matériel") - 0.3
T["warn"] = tw("avant de commencer") - 0.3
T["test"] = tw("le test d'abord") - 0.35
T["m1"] = tw("premier mouvement") - 0.4
T["m2"] = tw("deuxième mouvement") - 0.4
T["m3"] = tw("troisième mouvement") - 0.4
T["m4"] = tw("quatrième mouvement") - 0.4
T["m5"] = tw("cinquième mouvement") - 0.4
T["morph"] = tw("attention") - 0.4
T["prog"] = tw("voilà tes") - 0.4
T["bar"] = tw("et maintenant") - 0.4
T["cta"] = tw("écris ton temps") - 0.4
T["close"] = tw("tu n'avais pas") - 0.3
T["outro"] = tw("retrouve-nous") - 0.25
BOUNDS = ["hook2", "force", "road", "matos", "warn", "test", "m1", "m2", "m3", "m4", "m5", "morph", "prog", "bar", "cta", "close", "outro"]
CHAPTERS = [T["test"], T["m1"], T["m2"], T["m3"], T["m4"], T["m5"], T["prog"], T["bar"]]
SFX = []   # (file, time, gain dB)

scenes = []


def new(name, t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1)
    scenes.append(s)
    return s


def chapter_card(s, t0, kicker, title, top=640, hold=2.3):
    s.text(kicker, t0 + 0.1, top, 46, "#fff", out=t0 + hold)
    s.text(title, t0 + 0.25, top + 90, 112 if len(title) < 14 else 92, RD, out=t0 + hold)
    SFX.append(("whoosh", t0 - 0.05, -14))


# 1. accroche : le personnage, puis les jambes colorées
s = new("hook1", 0.0, T["hook2"])
s.img("v2-fiche-face", 0.1, top=230, height=1000)
s.chip("jambes fortes", tw("jambes"), 1260, "r")
s2 = new("hook2", T["hook2"], T["force"])
s2.img("v2-a4", T["hook2"] + 0.05, top=270, height=900)
s2.chip("talons au sol ?", tw("talons"), 1260, "y")

# 3. pas la force, l'espace
s = new("force", T["force"], T["road"])
tf = tw("force")
s.text("FORCE", T["force"] + 0.1, 560, 210, "#fff")
s.raw(f'<div id="{s.sid}-x" style="position:absolute;left:120px;top:690px;width:840px;height:26px;background:{RD};border-radius:13px;transform-origin:0 50%;opacity:0"></div>', "",
      f'tl.fromTo("#{s.sid}-x",{{scaleX:0,opacity:1}},{{scaleX:1,opacity:1,duration:.3,ease:"power3.out"}},at({r(tf + 0.05)}));')
s.text("ESPACE", tw("d'espace"), 900, 210, Y)

# 4. feuille de route
s = new("road", T["road"], T["matos"])
s.text("5", tw("5") - 0.05, 300, 560, Y)
s.text("MOUVEMENTS", tw("mouvements", T["road"]) - 0.1, 860, 110, "#fff")
s.chip("chevilles + hanches", tw("chevilles"), 1100, "")
s.chip("la règle", tw("la règle"), 1230, "b")
s.chip("un test", tw("un test"), 1360, "y")

# 5. matériel : 3 icônes
s = new("matos", T["matos"], T["warn"])
for n, (key, label) in enumerate((("sol", "le sol"), ("mur", "un mur"), ("serviette", "une serviette"))):
    x = 30 + n * 345
    tt = tw(label.split()[-1], T["matos"])
    i = s.nid("v")
    if key == "sol":
        s.raw(f'<svg class="ic" id="{i}" viewBox="0 0 300 240" style="left:{x}px;top:600px;width:330px;height:264px"><line x1="10" y1="200" x2="290" y2="200" stroke="#fff" stroke-width="8" stroke-dasharray="18 14" stroke-linecap="round"/></svg>',
              "", f'tl.fromTo("#{i}",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},at({r(tt - 0.1)}));')
    else:
        pn = "v2-p-mur" if key == "mur" else "v2-p-serviette-roulee"
        s.prop(pn, tt - 0.1, x, 330, top=620)
    s.raw(f'<div class="lbl" id="{i}l" style="left:{x - 15}px;top:900px;width:360px;font-size:54px">{label}</div>', "",
          f'tl.fromTo("#{i}l",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,ease:"power3.out"}},at({r(tt)}));')

# 6. avertissement santé
s = new("warn", T["warn"], T["test"])
s.text("AVANT DE COMMENCER", T["warn"] + 0.15, 520, 84, "#fff")
s.chip("blessure récente ?", tw("blessure"), 760, "r", size=60)
s.text("CHEVILLE · GENOU · HANCHE", tw("cheville", T["warn"]), 960, 62, "#fff")
s.chip("demande à ton médecin", tw("médecin"), 1180, "y", size=54)

# 7. le test
s = new("test", T["test"], T["m1"])
chapter_card(s, T["test"], "TEST DE DÉPART", "LE TEST")
ti = T["test"] + 2.2
s.img("v2-a4", ti, top=330, height=860)
tc = tw("chrono", ti)
ta = tw("arrêtes", tc)
cid = s.nid("k")
s.raw(f'<div class="t" id="{cid}" style="top:130px;font-size:190px;color:{Y}">0:00</div>', "",
      f'const k{s.sid}={{v:0}};tl.fromTo("#{cid}",{{opacity:0}},{{opacity:1,duration:.2,ease:"none"}},at({r(tc - 0.1)}));'
      f'tl.to(k{s.sid},{{v:{r(ta - tc)},duration:{r(ta - tc)},ease:"none",onUpdate:()=>{{const q=Math.floor(k{s.sid}.v);document.getElementById("{cid}").textContent="0:"+String(q).padStart(2,"0");}}}},at({r(tc)}));')
s.prop("v2-p-chrono", tc - 0.1, 40, 200, top=120)
s.chip("pieds largeur d'épaules", tw("écarte", ti), 1260, "", out=tw("descends", ti) - 0.1, size=46)
s.chip("squat le plus bas", tw("descends", ti), 1260, "", out=tw("joins", ti) - 0.1, size=46)
s.chip("talons au sol · dos droit", tw("talons", tw("descends", ti)), 1370, "y", size=46, out=tc - 0.1)
s.chip("mains jointes", tw("joins", ti), 1260, "", out=tc - 0.1, size=46)
s.chip("talons qui décollent = stop", ta, 1260, "r", size=46)
s.chip("note ton temps", tw("note", ta), 1370, "b", size=54)

# mouvements
PROPS = {"m2": [(0, "serviette", "v2-p-serviette-roulee")], "m3": [(0, "pliée", "v2-p-serviette-pliee")], "m4": [(0, "porte", "v2-p-porte")]}
MOVES = [
    ("m1", "m2", "MOUVEMENT 1", "CHEVILLE AU MUR", "v2-a1",
     [("10 par côté · 2 séries", "10", 0), ("le talon reste collé au sol", "le geste", 1), ("ta cheville bloque : le talon décolle", "quand", 0)]),
    ("m2", "m3", "MOUVEMENT 2", "FENTE BASSE", "v2-a2",
     [("serre la fesse (genou au sol)", "serre", 0), ("erreur : cambrer le dos", "l'erreur", 2), ("30 s par côté", "tiens", 1)]),
    ("m3", "m4", "MOUVEMENT 3", "LE PAPILLON", "v2-a3",
     [("dos long", "dos", 0), ("ne force jamais avec les mains", "ne", 2), ("30 s · assis sur une serviette si dur", "respire", 1)]),
    ("m4", "m5", "MOUVEMENT 4", "LE SQUAT TENU", "v2-b4",
     [("coudes vers l'extérieur", "coudes", 0), ("serviette sous les talons : une aide", "glisse", 1), ("20-30 s × 3 · repos 1 min", "tiens", 1)]),
    ("m5", "morph", "MOUVEMENT 5", "LE SQUAT LENT", "v2-a6",
     [("descente en 5 s", "descends", 0), ("2 séries de 5", "remonte", 1)]),
]
for a, b, kick, title, img, chips in MOVES:
    t0, t1 = T[a], T[b]
    s = new(a, t0, t1)
    chapter_card(s, t0, kick, title)
    ti = t0 + 2.3
    top = 290
    if a == "m4":
        tsw = tw("glisse", t0 + 0.5)
        s.img(img, ti, out=tsw - 0.05, top=top, height=900)
        s.pair("v2-a5", tsw, tsw + 0.8, top=top, height=900)
    elif os.path.exists(os.path.join(EP, f"assets/pose/{img}r.png")):
        s.pair(img, ti, ti + 1.3, top=top, height=900)
    else:
        s.img(img, ti, top=top, height=900)
    for pa, pw, pn in PROPS.get(a, []):
        s.prop(pn, max(tw(pw, t0 + 0.5), ti + 0.1), 780 if pn != "v2-p-porte" else 800, 220 if pn != "v2-p-porte" else 200)
    s.text(title, ti, 120, 66, RD)
    for txt, w, row, *_ in [(c[0], c[1], c[2]) for c in chips]:
        pass
    for k, (txt, w, row) in enumerate(chips):
        tt = max(tw(w, t0 + 0.5), ti + 0.15) if w else ti
        kind = "r" if row == 2 else ("y" if row == 1 else "")
        s.chip(txt, tt, 1235 + 95 * k, kind, size=40)

# 13. morphologie
s = new("morph", T["morph"], T["prog"])
s.img("v2-fiche-profil", T["morph"] + 0.1, top=290, height=900)
s.text("TA MORPHOLOGIE", T["morph"] + 0.2, 120, 76, "#fff")
s.chip("forme de la hanche", tw("forme", T["morph"]), 1250, "")
s.chip("ça pince ? écarte les pieds", tw("pince", T["morph"]), 1360, "y", size=46)

# 14. programme
s = new("prog", T["prog"], T["bar"])
s.text("LE PROGRAMME", T["prog"] + 0.15, 200, 92, RD)
for n, (d, w) in enumerate((("LUN", "lundi"), ("MER", "mercredi"), ("VEN", "vendredi"))):
    i = s.nid("d")
    x = 55 + n * 335
    s.raw(f'<div class="rowc" id="{i}" style="left:{x}px;width:300px;top:420px"><span class="chip y" style="font-size:78px;padding:50px 20px 56px;display:block">{d}</span></div>', "",
          f'tl.fromTo("#{i}",{{opacity:0,y:50,scale:.7}},{{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(2)"}},at({r(tw(w, T["prog"]))}));')
s.chip("10 min · 3 séances", tw("séances", T["prog"]), 760, "", size=56)
s.chip("5 mouvements · 2 tours", tw("mouvements", tw("séances", T["prog"])), 890, "b", size=56)
s.chip("juge à 12 semaines", tw("juge", T["prog"]), 1020, "y", size=56)
s.chip("articulation qui fait mal : stop", tw("articulation", T["prog"]), 1150, "r", size=46)

# 15. barème
s = new("bar", T["bar"], T["cta"])
chapter_card(s, T["bar"], "REFAIS TON TEMPS", "TON TEST", top=620, hold=2.2)
tb = T["bar"] + 2.2
rows = [("< 10 s", "versions faciles", tw("moins", T["bar"])), ("10-30 s", "le programme tel quel", tw("entre", T["bar"], 0)),
        ("30 s-1 min", "+ squat lent", tw("entre", T["bar"], 1)), ("> 1 min", "positions plus dures", tw("plus", tw("entre", T["bar"], 1)))]
for n, (v, t, tt) in enumerate(rows):
    i = s.nid("r")
    top = 330 + n * 215
    s.raw(f'<div class="rowc" id="{i}" style="top:{top}px"><span class="chip y" style="font-size:54px;min-width:270px">{v}</span>'
          f'<span class="chip" style="font-size:42px;margin-left:14px">{t}</span></div>', "",
          f'tl.fromTo("#{i}",{{opacity:0,x:-80}},{{opacity:1,x:0,duration:.35,ease:"power3.out"}},at({r(max(tt, tb))}));')
_first = min(r_[2] for r_ in rows)
s.img("v2-a4", tb, out=max(_first, tb + 0.5) - 0.05, top=330, height=860)
s.chip("reprends ton temps", tb + 0.1, 1260, "y", out=max(_first, tb + 0.5) - 0.05)
s.chip("repère d'entraîneur · pas un test médical", tw("repère", T["bar"]), 1260, "", size=40)

# 16. appel à l'action
s = new("cta", T["cta"], T["close"])
s.text("ÉCRIS TON TEMPS", T["cta"] + 0.2, 380, 100, Y)
s.text("EN COMMENTAIRE", T["cta"] + 0.5, 500, 100, "#fff")
s.chip("refais le test dans 4 semaines", tw("refais", T["cta"]), 760, "", size=54)
s.chip("abonne-toi · on compare", tw("abonne-toi", T["cta"]), 900, "b", size=54)

# 17. fin : pas la force, de l'espace
s = new("close", T["close"], T["outro"])
s.img("v2-fiche-face", T["close"] + 0.1, top=250, height=980)
s.chip("pas plus de force", tw("n'avais", T["close"]), 1260, "")
s.chip("plus d'espace", tw("d'espace", T["close"]), 1370, "y")

# 18. outro CaliBodi
s = new("outro", T["outro"], D)
s.raw('<img id="o-logo" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:400px;top:520px;width:280px;height:280px;border-radius:62px;opacity:0" />', "",
      f'tl.fromTo("#o-logo",{{opacity:0,scale:0,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(T["outro"] + 0.25)}));')
s.text("CaliBodi", T["outro"] + 0.55, 850, 150, "#fff", keep=True)
s.chip("calibodi.com", T["outro"] + 0.85, 1040, "y", size=84, keep=True)
SFX.append(("shimmer", T["outro"] + 0.2, -16))

# ------------------------------------------------------------------ écriture
os.makedirs(os.path.join(EP, "compositions/scenes"), exist_ok=True)
for f in os.listdir(os.path.join(EP, "compositions/scenes")):
    os.remove(os.path.join(EP, "compositions/scenes", f))
hosts = []
for k, sc in enumerate(scenes):
    start, dur, html = sc.build(k, last=(k == len(scenes) - 1))
    open(os.path.join(EP, f"compositions/scenes/{sc.sid}.html"), "w").write(html)
    hosts.append(f'<div id="el-{sc.sid}" data-composition-id="{sc.sid}" data-composition-src="compositions/scenes/{sc.sid}.html" data-start="{r(start)}" '
                 f'data-duration="{r(dur)}" data-track-index="{1 + k % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')


def build_captions():
    groups, cur = [], []
    for i, w in enumerate(WL):
        cur.append(i)
        end = re.search(r"[.?!:,;]$", w["word"]) is not None
        nxt = WL[i + 1]["start"] - w["end"] if i + 1 < len(WL) else 9
        if end or len(cur) >= 4 or nxt > 0.5:
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    html, js = [], []
    for gi, g in enumerate(groups):
        t0 = WL[g[0]]["start"]
        t1 = WL[g[-1]]["end"] + 0.1
        if gi + 1 < len(groups):
            t1 = min(t1, WL[groups[gi + 1][0]]["start"] - 0.01)
        spans = " ".join(f'<span class="cw" id="cw{i}">{esc(WL[i]["word"])}</span>' for i in g)
        html.append(f'<div class="cg" id="cg{gi}"><p>{spans}</p></div>')
        js.append(f'tl.set("#cg{gi}",{{opacity:1}},{r(t0)});tl.set("#cg{gi}",{{opacity:0}},{r(t1)});')
        for i in g:
            js.append(f'tl.set("#cw{i}",{{color:"{Y}"}},{r(WL[i]["start"])});tl.set("#cw{i}",{{color:"#fff"}},{r(min(WL[i]["end"], t1))});')
    style = """.cg { position: absolute; left: 50px; width: 980px; top: 1540px; height: 220px; display: flex; align-items: center; justify-content: center; opacity: 0; }
        .cg p { width: 100%; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 66px; line-height: 1.08; letter-spacing: -.02em;
                color: #fff; -webkit-text-stroke: 9px #000; paint-order: stroke fill; }
        .cw { display: inline-block; margin: 0 .06em; color: #fff; }"""
    return sub("captions", D, style, '        <div id="capwrap">' + "".join(html) + "</div>", "\n".join("            " + j for j in js))


def build_hud():
    notches = "".join(f'<i style="left:{c / D * 100:.2f}%"></i>' for c in CHAPTERS)
    body = f'        <div id="pb"><div id="pb-fill"></div>{notches}</div>'
    style = """#pb { position: absolute; left: 40px; right: 40px; top: 46px; height: 8px; border-radius: 4px; background: rgba(255,255,255,.22); overflow: hidden; }
        #pb-fill { position: absolute; inset: 0; background: #F9AD01; transform-origin: 0% 50%; }
        #pb i { position: absolute; top: 0; width: 5px; height: 8px; background: #000; }"""
    js = f'tl.fromTo("#pb-fill",{{scaleX:0}},{{scaleX:{r(D / D)},duration:{r(D)},ease:"none"}},0);'
    return sub("hud", D, style, body, "            " + js)


open(os.path.join(EP, "compositions/captions.html"), "w").write(build_captions())
open(os.path.join(EP, "compositions/hud.html"), "w").write(build_hud())
json.dump({"sfx": SFX, "duration": D}, open(os.path.join(EP, "source/sfx-plan.json"), "w"))

aud = [f'<audio id="voice" src="assets/voice/voice.wav" data-start="0" data-duration="{r(min(D, words["duration"]))}" data-track-index="10" data-volume="1"></audio>']
if os.path.exists(os.path.join(EP, "assets/audio/sfx.wav")):
    aud.append(f'<audio id="sfx" src="assets/audio/sfx.wav" data-start="0" data-duration="{r(D)}" data-track-index="12" data-volume="1"></audio>')
layer = lambda cid, ti, kind="graphics": (f'<div id="el-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" '
                                         f'data-duration="{r(D)}" data-track-index="{ti}" data-track-kind="{kind}" data-width="{W}" data-height="{H}"></div>')
index = f"""<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Squat profond</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
{FONTS}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; background:#000; }}
      #cam {{ position:absolute; inset:0; }}
      [data-composition-id="main"] div[data-composition-src] {{ position:absolute; inset:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(D)}" data-width="{W}" data-height="{H}">
      <div id="cam">
        {(chr(10) + "        ").join(hosts)}
      </div>
      {layer("captions", 5, "captions")}
      {layer("hud", 6)}
      {(chr(10) + "      ").join(aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(EP, "index.html"), "w").write(index)
print(f"ink built · {D}s · {len(scenes)} scènes · {len(SFX)} bruitages")
