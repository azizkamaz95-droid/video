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
Y, O, BL, RD = "#F9AD01", "#ED7417", "#F9AD01", "#ED7417"   # palette du personnage : jaune, orange, blanc, noir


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


import difflib, bisect
_old = json.load(open(os.path.join(EP, "source/words-v1.json")))["words"]
_sm = difflib.SequenceMatcher(a=[norm(w["word"]) for w in _old], b=NW, autojunk=False)
_ox, _ny = [0.0], [0.0]
for _a, _b, _n in _sm.get_matching_blocks():
    for _j in range(_n):
        _x, _y = _old[_a + _j]["start"], WL[_b + _j]["start"]
        if _x > _ox[-1] and _y > _ny[-1]:
            _ox.append(_x); _ny.append(_y)
_ox.append(_old[-1]["end"] + 0.7); _ny.append(D)


def M(t):
    """temps de l'ancienne voix -> temps de la voix ElevenLabs (interpolation entre mots identiques)"""
    i = min(max(bisect.bisect_right(_ox, t) - 1, 0), len(_ox) - 2)
    return round(_ny[i] + (t - _ox[i]) * (_ny[i + 1] - _ny[i]) / (_ox[i + 1] - _ox[i]), 3)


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
.t { z-index: 5; position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 900; color: #fff;
     text-transform: uppercase; letter-spacing: -.02em; line-height: 1.02; opacity: 0; }
.rowc { z-index: 5; position: absolute; left: 0; width: 1080px; text-align: center; opacity: 0; white-space: nowrap; }
.chip { display: inline-block; padding: 18px 38px 22px; border-radius: 26px; background: rgba(255,255,255,.10); border: 4px solid rgba(255,255,255,.55);
        font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 50px; line-height: 1.05; color: #fff; text-transform: uppercase; letter-spacing: -.01em; }
.chip.y { background: linear-gradient(120deg, #F9AD01, #ED7417); border-color: #F9AD01; color: #111; }
.chip.r { background: #ED7417; border-color: #ED7417; color: #fff; }
.chip.b { background: #fff; border-color: #fff; color: #111; }
.inner { position: absolute; inset: 0; transform: scale(.88); transform-origin: 50% 0%; }
.wipe { position: absolute; inset: 0; z-index: 30; background: linear-gradient(100deg, #F9AD01 0%, #ED7417 100%); transform: translateX(-105%); }
.lbl { position: absolute; font-family: "Montserrat", sans-serif; font-weight: 800; color: #fff; text-transform: uppercase; opacity: 0; text-align: center; }
svg.ic { z-index: 6; position: absolute; opacity: 0; overflow: visible; }
"""


class Scene:
    def __init__(self, sid, t0, t1, mapped=False):
        self.sid, self.t0, self.t1, self.mapped = sid, t0, t1, mapped
        self.html, self.css, self.js, self.n = [], [], [], 0
        self.chips = []
        self.outer = []

    def tm(self, t):
        return M(t) if self.mapped else t

    def wipe(self, t):
        i = self.nid("wp")
        self.outer.append(f'<div class="wipe" id="{i}"></div>')
        self.add_js(f'tl.fromTo("#{i}",{{xPercent:-105}},{{xPercent:0,duration:.26,ease:"power3.in"}},at({r(t)}));'
                    f'tl.to("#{i}",{{xPercent:105,duration:.3,ease:"power3.out"}},at({r(t + 0.26)}));')
        SFX.append(("whoosh", self.tm(t), -12))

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
        self.chips.append([i, top, t, out])
        SFX.append(("tick", self.tm(t), -22))
        return i

    def prop(self, name, t, left, width, top=240):
        i = self.nid("p")
        self.html.append(f'<img class="pose" id="{i}" src="assets/pose/{name}.png" alt="" />')
        self.css.append(f"#{i} {{ left: {left}px; top: {top}px; width: {width}px; height: auto; }}")
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:.5,y:30}},{{opacity:1,scale:1,y:0,duration:.35,ease:"back.out(2)"}},at({r(t)}));')
        return i

    def shot(self, name, t0, t1, z0=1.0, z1=1.1, fx=.5, fy=.5, top=240, height=1000, left=40, width=1000, tremble=0):
        i = self.nid("i")
        self.html.append(f'<img class="pose" id="{i}" src="assets/pose/{name}.png" alt="" />')
        self.css.append(f"#{i} {{ top: {top}px; height: {height}px; left: {left}px; width: {width}px; transform-origin: {fx * 100:.0f}% {fy * 100:.0f}%; }}")
        d = max(t1 - t0, 0.3)
        js = (f'tl.fromTo("#{i}",{{opacity:0,scale:{z0}}},{{opacity:1,duration:.08,ease:"none"}},at({r(t0)}));'
              f'tl.fromTo("#{i}",{{scale:{z0}}},{{scale:{z1},duration:{r(d)},ease:"none",immediateRender:false}},at({r(t0)}));'
              f'tl.to("#{i}",{{opacity:0,duration:.06,ease:"none",immediateRender:false}},at({r(t1 - 0.06)}));')
        if tremble:
            js += f'tl.fromTo("#{i}",{{x:-{tremble}}},{{x:{tremble},duration:.07,ease:"none",yoyo:true,repeat:{int(d / 0.07)},immediateRender:false}},at({r(t0)}));'
        self.add_js(js)
        return i

    def cut(self, name, t0, t1, tcol=None, **kw):
        """une prise coloriée apparaît en fondu si la version « r » existe"""
        if os.path.exists(os.path.join(EP, f"assets/pose/{name}r.png")):
            return self.pair(name, t0, tcol or t0 + 0.8, out=t1, top=kw.get("top", 240), height=kw.get("height", 1000))
        return self.shot(name, t0, t1, **kw)

    def ring(self, t0, t1, secs, left=410, top=1210, size=260, color="#F9AD01"):
        i = self.nid("r")
        self.html.append(f'<div id="{i}" style="position:absolute;left:{left}px;top:{top}px;width:{size}px;height:{size}px;opacity:0">'
                         f'<svg viewBox="0 0 100 100" width="{size}" height="{size}"><circle cx="50" cy="50" r="44" fill="none" stroke="rgba(255,255,255,.22)" stroke-width="8"/>'
                         f'<circle id="{i}c" cx="50" cy="50" r="44" fill="none" stroke="{color}" stroke-width="8" stroke-linecap="round" stroke-dasharray="276.5" stroke-dashoffset="0" transform="rotate(-90 50 50)"/></svg>'
                         f'<div id="{i}n" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Montserrat,sans-serif;font-weight:900;font-size:{int(size * .36)}px;color:#fff">{secs}</div></div>')
        d = max(t1 - t0, 0.3)
        self.add_js(f'const q{i.replace("-", "_")}={{v:0}};tl.fromTo("#{i}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},at({r(t0)}));'
                    f'tl.to("#{i}c",{{strokeDashoffset:276.5,duration:{r(d)},ease:"none"}},at({r(t0)}));'
                    f'tl.to(q{i.replace("-", "_")},{{v:1,duration:{r(d)},ease:"none",onUpdate:()=>{{document.getElementById("{i}n").textContent=Math.max(0,Math.ceil({secs}*(1-q{i.replace("-", "_")}.v)));}}}},at({r(t0)}));'
                    f'tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at({r(t1)}));')

    def counter(self, t0, t1, v0, v1, top, size, color="#F9AD01", suffix="", out=None):
        i = self.nid("k")
        self.html.append(f'<div class="t" id="{i}">{v0}{suffix}</div>')
        self.css.append(f"#{i} {{ top: {top}px; font-size: {size}px; color: {color}; text-transform: none; }}")
        self.add_js(f'const q{i.replace("-", "_")}={{v:{v0}}};tl.fromTo("#{i}",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:.25,ease:"power3.out"}},at({r(t0)}));'
                    f'tl.to(q{i.replace("-", "_")},{{v:{v1},duration:{r(max(t1 - t0, .3))},ease:"none",onUpdate:()=>{{document.getElementById("{i}").textContent=Math.round(q{i.replace("-", "_")}.v)+"{suffix}";}}}},at({r(t0)}));'
                    + (f'tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at({r(out)}));' if out else ""))

    def cross(self, t, left=390, top=420, size=300, color="#ED7417", out=None):
        i = self.nid("x")
        self.html.append(f'<svg class="ic" id="{i}" viewBox="0 0 100 100" style="left:{left}px;top:{top}px;width:{size}px;height:{size}px">'
                         f'<path d="M12 12 L88 88 M88 12 L12 88" stroke="{color}" stroke-width="14" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" id="{i}p"/></svg>')
        SFX.append(("thump", self.tm(t), -14))
        self.add_js(f'tl.set("#{i}",{{opacity:1}},at({r(t)}));tl.to("#{i}p",{{strokeDashoffset:0,duration:.3,ease:"power2.out"}},at({r(t)}));'
                    + (f'tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at({r(out)}));' if out else ""))

    def arrow(self, t, x0, y0, x1, y1, color="#F9AD01", out=None):
        i = self.nid("a")
        import math
        ang = math.atan2(y1 - y0, x1 - x0)
        hx = [(x1 - 34 * math.cos(ang - 0.45), y1 - 34 * math.sin(ang - 0.45)), (x1 - 34 * math.cos(ang + 0.45), y1 - 34 * math.sin(ang + 0.45))]
        self.html.append(f'<svg class="ic" id="{i}" viewBox="0 0 1080 1920" style="left:0;top:0;width:1080px;height:1920px">'
                         f'<path id="{i}p" d="M{x0} {y0} L{x1} {y1}" stroke="{color}" stroke-width="16" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
                         f'<path id="{i}h" d="M{hx[0][0]:.0f} {hx[0][1]:.0f} L{x1} {y1} L{hx[1][0]:.0f} {hx[1][1]:.0f}" stroke="{color}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>')
        self.add_js(f'tl.set("#{i}",{{opacity:1}},at({r(t)}));tl.to("#{i}p",{{strokeDashoffset:0,duration:.35,ease:"power2.out"}},at({r(t)}));tl.to("#{i}h",{{strokeDashoffset:0,duration:.2,ease:"power2.out"}},at({r(t + 0.3)}));'
                    + (f'tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at({r(out)}));' if out else ""))

    def sweat(self, t0, t1, xs, y0=620, fall=220):
        for k, x in enumerate(xs):
            i = self.nid("s")
            self.html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y0}px;width:22px;height:34px;border-radius:50% 50% 50% 50% / 60% 60% 40% 40%;background:#bfe3ff;border:3px solid #fff;opacity:0"></div>')
            per = 0.9 + 0.17 * k
            n = max(int((t1 - t0) / per), 1)
            self.add_js(f'tl.fromTo("#{i}",{{opacity:0,y:0}},{{opacity:1,y:{fall},duration:{per},ease:"power1.in",repeat:{n - 1},immediateRender:false}},at({r(t0 + 0.15 * k)}));'
                        f'tl.set("#{i}",{{opacity:0}},at({r(t1)}));')

    def row_imgs(self, items, top=640, w=190, gap=15, left0=35):
        """items: [(name, t)] petites vignettes qui apparaissent l'une après l'autre"""
        for k, (name, t) in enumerate(items):
            i = self.nid("v")
            self.html.append(f'<img class="pose" id="{i}" src="assets/pose/{name}.png" alt="" />')
            self.css.append(f"#{i} {{ left: {left0 + k * (w + gap)}px; top: {top}px; width: {w}px; height: {int(w * 1.9)}px; }}")
            self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:.4,y:40}},{{opacity:1,scale:1,y:0,duration:.3,ease:"back.out(2)"}},at({r(t)}));')

    def weeks(self, t0, t1, top=640):
        for k in range(12):
            i = self.nid("w")
            x = 90 + (k % 4) * 235
            y = top + (k // 4) * 200
            tt = t0 + (t1 - t0) * k / 12
            self.html.append(f'<div id="{i}" style="position:absolute;left:{x}px;top:{y}px;width:210px;height:170px;border-radius:24px;border:4px solid rgba(255,255,255,.4);opacity:0;font-family:Montserrat,sans-serif;font-weight:900;font-size:56px;color:#fff;display:flex;align-items:center;justify-content:center">S{k + 1}</div>')
            self.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.25,ease:"back.out(2)"}},at({r(tt)}));'
                        f'tl.to("#{i}",{{backgroundColor:"#F9AD01",color:"#111",borderColor:"#F9AD01",duration:.2,ease:"none"}},at({r(tt + 0.25)}));')

    def raw(self, html, css, js=""):
        self.html.append(html)
        self.css.append(css)
        if js:
            self.add_js(js)

    def build(self, k, last=False):
        n0 = self.tm(self.t0)
        n1 = self.tm(self.t1)
        start = max(0, n0 - 0.1)
        end = D if last else min(D, n1 + 0.1)
        dur = end - start
        if self.mapped:
            lo, hi = self.t0 - 6, self.t1 + 6
            pts = [(x, y) for x, y in zip(_ox, _ny) if lo <= x <= hi]
            if len(pts) < 2:
                pts = [(self.t0, n0), (self.t1, n1)]
            mx = json.dumps([round(x, 3) for x, _ in pts]); my = json.dumps([round(y, 3) for _, y in pts])
            js = [f"const MX={mx},MY={my};const Mf=(t)=>{{let i=0;while(i<MX.length-2&&t>=MX[i+1])i++;return MY[i]+(t-MX[i])*(MY[i+1]-MY[i])/(MX[i+1]-MX[i]);}};",
                  f"const at=(t)=>+Math.max(0,Mf(t)-{r(start)}).toFixed(3);"]
        else:
            js = [f"const at=(t)=>+Math.max(0,t-{r(start)}).toFixed(3);"]
        if k > 0:
            js.append(f'tl.fromTo("#{self.sid}",{{opacity:0}},{{opacity:1,duration:.18,ease:"none"}},0);')
        if not last:
            js.append(f'tl.fromTo("#{self.sid}",{{opacity:1}},{{opacity:0,duration:.14,ease:"none",immediateRender:false}},{r(dur - 0.14)});')
        for c in self.chips:
            cid, ctop, ct, cout = c
            if cout is None:
                nxt = [x[2] for x in self.chips if x[1] == ctop and x[2] > ct + 0.01]
                cout = min((min(nxt) - 0.05) if nxt else 1e9, ct + 2.6, self.t1)
            js.append(f'tl.to("#{cid}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},{r(max(self.tm(cout) - start, 0.3))});')
        js += self.js
        body = f'        <div class="shot" id="{self.sid}"><div class="inner">' + "".join(self.html) + "</div>" + "".join(self.outer) + "</div>"
        css = BASE_CSS + "\n".join(self.css)
        return start, dur, sub(self.sid, dur, css, body, "\n".join("            " + j for j in js))


# ------------------------------------------------------------------ repères de temps
T = {"outro": tw("retrouve-nous") - 0.25}


def tw_old(seq, after=0.0):
    q = [norm(x) for x in seq.split()]
    ow = [norm(w["word"]) for w in _old]
    for i in range(len(ow) - len(q) + 1):
        if ow[i:i + len(q)] == q and _old[i]["start"] >= after - 1e-6:
            return _old[i]["start"]
    raise SystemExit(f"mot introuvable (ancienne voix) : {seq!r}")


SCN = [(0.0, 11.3), (11.3, 19.4), (19.4, 23.7), (23.7, 30.8), (30.8, 54.5), (54.5, 78.4), (78.4, 95.7), (95.7, 112.0), (112.0, 132.3),
       (132.3, 141.4), (141.4, 152.2), (152.2, 179.0), (179.0, 201.2), (201.2, 208.2), (208.2, 213.5), (213.5, D)]
CHAPTERS = [M(x) for x in (30.8, 54.5, 78.4, 95.7, 112.0, 132.3, 152.2, 179.0)]
SFX = []
scenes = []


def new(i):
    s = Scene(f"s{len(scenes) + 1}", SCN[i][0], SCN[i][1], mapped=True)
    scenes.append(s)
    return s


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def card(s, t0, kicker, title, hold=2.1, top=700):
    s.wipe(t0 - 0.05)
    s.text(kicker, t0 + 0.3, top, 46, "#fff", out=t0 + hold)
    s.text(title, t0 + 0.4, top + 90, 112 if len(title) < 14 else 92, Y, out=t0 + hold)


# ---- accroche (nouvelle voix : temps réels de la voix ElevenLabs)
s = newh(0.0, 10.4)
s.shot("v2-fiche-face", 0.0, 1.9, 1.0, 1.12, top=230, height=1000)
s.text("POSE TON", 0.05, 160, 150, "#fff", out=1.8)
s.text("TÉLÉPHONE", 0.3, 320, 150, Y, out=1.8)
s.shot("v2-a6", 1.9, 3.1, 1.0, 1.1, top=270, height=900)
s.shot("v2-a4", 3.1, 4.8, 1.0, 1.12, top=330, height=860)
s.chip("talons au sol", 3.7, 1260, "y")
s.shot("v3-e-talons-leves", 4.85, 5.95, 1.0, 1.1, top=300, height=900)
s.chip("tes talons décollent ?", 4.95, 1260, "r")
s.shot("v3-e-dos-rond", 5.95, 7.25, 1.0, 1.1, top=300, height=900)
s.chip("ton dos s'arrondit ?", 6.05, 1260, "r")
s.shot("v3-g-visage-34", 7.3, 8.35, 1.0, 1.12, top=240, height=1000)
s.chip("écoute bien", 7.4, 1260, "y")
s.shot("v3-m-cuisse", 8.4, 10.45, 1.1, 1.22, top=200, height=1000)
s.text("FORCE", 8.55, 620, 210, "#fff", out=10.4)
s.raw(f'<div id="{s.sid}-fx" style="position:absolute;left:120px;top:750px;width:840px;height:26px;background:{O};border-radius:13px;transform-origin:0 50%;opacity:0"></div>', "",
      f'tl.fromTo("#{s.sid}-fx",{{scaleX:0,opacity:1}},{{scaleX:1,opacity:1,duration:.3,ease:"power3.out"}},at(9.4));tl.to("#{s.sid}-fx",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at(10.4));')
SFX.append(("thump", 9.4, -12))

s = newh(10.4, 21.0)
s.shot("v3-m-cuisse", 10.5, 11.75, 1.0, 1.18, top=200, height=1000)
s.chip("jambes fortes", 10.7, 1260, "y")
s.shot("v3-g-visage-face", 11.8, 13.75, 1.0, 1.12, top=220, height=1000)
s.sweat(11.8, 13.75, [380, 590, 700], y0=700)
s.chip("du sport depuis des mois", 12.0, 1260, "")
s.shot("v3-g-pied-talon-leve", 13.8, 15.65, 1.0, 1.12, top=250, height=950)
s.chip("et pourtant, tu bloques", 14.0, 1260, "r")
s.shot("v3-g-pied-sol", 15.7, 17.45, 1.0, 1.15, top=250, height=950)
s.chip("tes chevilles", 16.9, 1260, "y")
s.shot("v4-p2-bassins", 17.5, 18.65, 1.0, 1.15, top=350, height=700)
s.chip("tes hanches", 17.6, 1260, "y")
s.shot("v2-a6", 18.7, 21.1, 1.0, 1.12, top=290, height=900)
s.chip("ça se travaille", 19.8, 1260, "y")
SFX.append(("check", 19.85, -14))

s = newh(21.0, 25.5)
s.text("5", 21.55, 200, 480, Y, out=25.3)
s.text("MOUVEMENTS", 21.9, 720, 110, "#fff", out=25.3)
s.row_imgs([("v2-a1", 22.3), ("v2-a2", 22.7), ("v2-a3", 23.1), ("v2-a4", 23.5), ("v2-a6", 23.9)], top=950)
s.chip("une règle simple", tw("règle", 21.0), 1260, "y")
s.chip("un test", tw("test", 21.0), 1260, "")
s.chip("à refaire dans 4 semaines", tw("semaines", 21.0) - 0.3, 1260, "y", size=44)

s = newh(25.5, 29.1)
s.text("LE MATÉRIEL ?", 25.6, 560, 110, "#fff", out=26.5)
s.raw('<svg class="ic" id="m1" viewBox="0 0 300 240" style="left:60px;top:560px;width:960px;height:560px"><line x1="10" y1="200" x2="290" y2="200" stroke="#fff" stroke-width="8" stroke-dasharray="18 14" stroke-linecap="round"/></svg>', "",
      f'tl.fromTo("#m1",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},at({r(tw("sol", 26.5) - 0.1)}));tl.to("#m1",{{opacity:0,duration:.12,ease:"none",immediateRender:false}},at({r(tw("mur", 26.5) - 0.05)}));')
s.text("LE SOL", tw("sol", 26.5), 1130, 110, "#fff", out=tw("mur", 26.5) - 0.05)
s.shot("v2-p-mur", tw("mur", 26.5) - 0.05, tw("serviette", 26.5) - 0.05, 1.0, 1.1, top=300, height=800, left=140, width=800)
s.text("UN MUR", tw("mur", 26.5), 1150, 110, "#fff", out=tw("serviette", 26.5) - 0.05)
s.shot("v2-p-serviette-roulee", tw("serviette", 26.5) - 0.05, 29.2, 1.0, 1.12, top=400, height=620, left=90, width=900)
s.text("UNE SERVIETTE", tw("serviette", 26.5), 1160, 100, "#fff")

s = newh(29.1, 35.5)
s.text("AVANT DE COMMENCER", 29.2, 540, 84, "#fff", out=30.35)
_tc, _tg, _th = tw("cheville", 30.4), tw("genou", 30.4), tw("hanche", 30.4)
s.shot("v3-g-pied-sol", 30.4, _tg - 0.05, 1.0, 1.12, top=240, height=950)
s.chip("cheville", _tc, 1260, "r")
s.shot("v3-g-genou-mur", _tg - 0.05, _th - 0.05, 1.0, 1.12, top=240, height=950)
s.chip("genou", _tg, 1260, "r")
s.shot("v3-m-fessiers", _th - 0.05, 33.55, 1.0, 1.12, top=240, height=950)
s.chip("hanche", _th, 1260, "r")
s.raw('<svg class="ic" id="med" viewBox="0 0 100 100" style="left:340px;top:420px;width:400px;height:400px"><path d="M38 8 H62 V38 H92 V62 H62 V92 H38 V62 H8 V38 H38 Z" fill="#ED7417"/></svg>', "",
      'tl.fromTo("#med",{opacity:0,scale:.3,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.4)"},at(33.6));')
s.text("TON MÉDECIN", 33.8, 900, 120, "#fff")

# ---- 5. le test
s = new(4)
card(s, 30.8, "TEST DE DÉPART", "LE TEST", hold=2.3)
s.shot("v2-p-chrono", 33.0, 34.3, 1.0, 1.15, top=380, height=720, left=140, width=800)
s.text("POINT DE DÉPART", 33.1, 1200, 80, Y, out=34.25)
s.shot("v2-fiche-face", 34.3, 36.4, 1.0, 1.1, top=230, height=1000)
s.raw('<svg class="ic" id="sh" viewBox="0 0 1080 300" style="left:0;top:1100px;width:1080px;height:300px"><path d="M300 150 H780 M300 150 L340 110 M300 150 L340 190 M780 150 L740 110 M780 150 L740 190" stroke="#F9AD01" stroke-width="14" stroke-linecap="round" fill="none"/></svg>', "",
      'tl.fromTo("#sh",{opacity:0,scaleX:.5},{opacity:1,scaleX:1,duration:.4,ease:"back.out(2)"},at(35.0));tl.to("#sh",{opacity:0,duration:.15,ease:"none",immediateRender:false},at(36.3));')
s.chip("largeur d'épaules", 34.5, 1260, "", out=36.3)
s.shot("v2-a6", 36.5, 38.0, 1.0, 1.1, top=270, height=900)
s.shot("v3-g-pied-sol", 38.0, 39.2, 1.0, 1.12, top=240, height=950)
s.chip("talons au sol", 38.1, 1260, "y")
s.shot("v3-m-dos-epaules", 39.2, 41.1, 1.0, 1.1, top=230, height=1000)
s.chip("dos droit", 39.4, 1260, "")
s.shot("v3-g-mains-jointes", 41.2, 42.9, 1.0, 1.1, top=230, height=1000)
s.chip("mains jointes", 41.4, 1260, "")
tc, ta = 43.0, tw_old("arrêtes", 43.0)
s.shot("v2-a4", 43.0, 44.4, 1.0, 1.1, top=330, height=860)
s.shot("v3-g-visage-face", 44.4, 46.05, 1.0, 1.1, top=360, height=860)
s.sweat(44.4, 46.05, [380, 600, 720], y0=700)
s.chip("respire et tiens", 44.5, 1260, "b")
cid = s.nid("k")
s.raw(f'<div class="t" id="{cid}" style="top:110px;font-size:190px;color:{Y}">0:00</div>', "",
      f'const k{s.sid}={{v:0}};tl.fromTo("#{cid}",{{opacity:0}},{{opacity:1,duration:.2,ease:"none"}},at({tc}));'
      f'tl.to(k{s.sid},{{v:{r(ta - tc)},duration:{r(ta - tc)},ease:"none",onUpdate:()=>{{const q=Math.floor(k{s.sid}.v);document.getElementById("{cid}").textContent="0:"+String(q).padStart(2,"0");}}}},at({tc}));')
s.shot("v3-e-talons-leves", 46.1, 47.2, 1.0, 1.1, top=360, height=840)
s.shot("v3-g-pied-talon-leve", 47.2, 48.85, 1.0, 1.1, top=360, height=860)
s.chip("talons qui décollent = stop", 46.3, 1260, "r")
s.shot("v3-g-visage-34", 48.9, 51.1, 1.0, 1.12, top=240, height=1000)
s.chip("douleur vive : tu arrêtes tout", 49.0, 1260, "r", size=44)
s.shot("v2-p-chrono", 51.2, 52.2, 1.0, 1.15, top=380, height=720, left=140, width=800)
s.chip("note ton temps", 51.3, 1260, "b")
s.text("?", 52.3, 520, 620, Y)
s.chip("tu sauras à la fin", 52.6, 1260, "y")

# ---- mouvement 1
s = new(5)
card(s, 54.5, "MOUVEMENT 1", "CHEVILLE AU MUR", hold=2.4)
s.shot("v4-p1-mur-main", 57.0, 59.2, 1.0, 1.15, top=240, height=1000)
s.chip("à une main du mur", 57.5, 1260, "")
s.shot("v4-p1-genou-mur", 59.25, 61.6, 1.0, 1.18, top=230, height=1000)
s.chip("genou vers le mur", 59.5, 1260, "b")
s.text("LE GESTE QUI CHANGE TOUT", 62.3, 680, 70, "#fff", out=63.7)
s.shot("v3-g-pied-sol", 63.8, 65.6, 1.0, 1.15, top=240, height=950)
s.chip("le talon reste collé au sol", 63.9, 1260, "y")
s.shot("v4-p1-pied-loin", 65.7, 68.7, 1.0, 1.1, top=230, height=1000)
s.chip("trop facile : recule le pied", 66.0, 1260, "")
s.arrow(66.3, 760, 760, 440, 760, out=68.6)
s.cut("v2-a1", 68.8, 71.0, tcol=69.6, top=290, height=900)
s.counter(68.9, 70.7, 0, 10, 120, 170, suffix=" × 2")
s.text("POURQUOI ?", 71.1, 640, 130, "#fff", out=72.0)
s.shot("v3-m-mollet", 72.1, 74.6, 1.0, 1.12, top=230, height=1000)
s.chip("ta cheville bloque", 72.3, 1260, "")
s.shot("v4-p1-talon-leve-mur", 74.7, 76.1, 1.0, 1.1, top=230, height=1000)
s.chip("le talon décolle", 74.9, 1260, "r")
s.shot("v3-e-dos-rond", 76.1, 78.5, 1.0, 1.1, top=300, height=900)
s.chip("le dos s'arrondit", 76.3, 1260, "r")

# ---- mouvement 2
s = new(6)
card(s, 78.4, "MOUVEMENT 2", "FENTE BASSE", hold=2.2)
s.cut("v2-a2", 80.7, 83.4, tcol=82.0, top=290, height=900)
s.chip("un genou au sol", 81.0, 1260, "")
s.shot("v2-a2", 83.5, 85.9, 1.1, 1.35, fx=.62, fy=.7, top=290, height=900)
s.arrow(83.8, 380, 600, 560, 600, out=85.6)
s.chip("bassin vers l'avant · buste droit", 83.7, 1260, "y", size=44)
s.shot("v3-m-fessiers", 86.1, 88.5, 1.0, 1.12, top=230, height=1000)
s.chip("serre la fesse", 86.2, 1260, "b")
s.shot("v3-e-fente-cambre", 88.6, 90.9, 1.0, 1.1, top=300, height=900)
s.chip("erreur : cambrer le dos", 88.8, 1260, "r")
s.cross(89.0, left=700, top=300, size=240, out=90.8)
s.shot("v4-p1-genou-serviette", 91.0, 93.7, 1.0, 1.12, top=250, height=950)
s.chip("ça tire ? une serviette dessous", 91.2, 1260, "y", size=44)
s.cut("v2-a2", 93.8, 95.8, tcol=94.2, top=290, height=900)
s.ring(93.9, 95.7, 30, left=760, top=1180, size=240)

# ---- mouvement 3
s = new(7)
card(s, 95.7, "MOUVEMENT 3", "LE PAPILLON", hold=2.3)
s.shot("v4-p2-plantes-pieds", 98.0, 99.9, 1.0, 1.15, top=330, height=800)
s.chip("plantes des pieds ensemble", 98.5, 1260, "")
s.shot("v2-a3", 99.9, 101.45, 1.0, 1.1, top=300, height=900)
s.shot("v2-a3", 101.5, 103.0, 1.12, 1.28, fx=.5, fy=.75, top=300, height=900)
s.arrow(101.8, 190, 640, 190, 800, out=103.6)
s.arrow(101.8, 890, 640, 890, 800, out=103.6)
s.chip("dos long · genoux qui tombent", 101.9, 1260, "y", size=44)
s.shot("v3-e-papillon-force", 104.2, 106.5, 1.0, 1.1, top=300, height=900)
s.chip("ne force jamais avec les mains", 104.4, 1260, "r", size=44)
s.cross(104.8, left=700, top=300, size=240, out=106.4)
s.shot("v2-a3", 106.6, 108.85, 1.0, 1.1, top=300, height=900)
s.ring(106.7, 108.7, 30, left=760, top=1180, size=240)
s.text("TROP DUR ?", 108.9, 640, 130, "#fff", out=109.8)
s.shot("v4-p2-papillon-serviette", 109.9, 112.1, 1.0, 1.12, top=300, height=900)
s.chip("assis sur une serviette pliée", 110.1, 1260, "y", size=44)

# ---- mouvement 4
s = new(8)
card(s, 112.0, "MOUVEMENT 4", "LE SQUAT TENU", hold=2.2)
s.shot("v2-a4", 114.4, 116.5, 1.0, 1.12, top=330, height=860)
s.chip("même geste que ton test", 114.8, 1260, "")
s.shot("v2-b4", 116.5, 118.4, 1.0, 1.12, top=320, height=880)
s.shot("v4-p2-coudes-genoux", 118.4, 120.6, 1.0, 1.15, top=320, height=880)
s.chip("coudes vers l'extérieur", 118.6, 1260, "b")
s.shot("v3-e-talons-leves", 120.7, 122.0, 1.0, 1.08, top=300, height=900)
s.chip("tes talons décollent ?", 120.8, 1260, "r")
s.shot("v4-p1-talons-serviette", 122.0, 124.0, 1.0, 1.12, top=250, height=950)
s.chip("serviette roulée dessous", 122.2, 1260, "y")
s.text("UNE AIDE, PAS DE LA TRICHE", 124.2, 700, 66, "#fff", out=126.0)
s.shot("v4-p3-tremble", 126.1, 128.0, 1.0, 1.1, top=300, height=900, tremble=4)
s.sweat(126.1, 129.7, [330, 520, 690], y0=420)
s.chip("20-30 s × 3", 126.3, 1260, "")
s.ring(127.9, 129.7, 60, left=760, top=1180, size=240)
s.text("TROP DUR ?", 129.8, 640, 130, "#fff", out=130.5)
s.shot("v4-p2-porte", 130.6, 132.4, 1.0, 1.1, top=300, height=900)
s.chip("tiens-toi à une porte", 130.8, 1260, "y")

# ---- mouvement 5
s = new(9)
card(s, 132.3, "MOUVEMENT 5", "LE SQUAT LENT", hold=2.2)
s.cut("v2-a6", 134.6, 137.4, tcol=135.8, top=290, height=900)
s.ring(134.9, 136.9, 5, left=760, top=1180, size=240)
s.chip("descends en 5 s", 135.0, 1330, "", size=44)
s.counter(137.5, 138.4, 0, 2, 120, 170, suffix=" séries de 5")
s.shot("v3-m-cuisse", 138.4, 140.0, 1.0, 1.15, top=230, height=1000)
s.chip("ta force travaille tout en bas", 138.8, 1260, "b", size=44)
s.shot("v2-a4", 140.0, 141.5, 1.0, 1.1, top=330, height=860)

# ---- morphologie
s = new(10)
s.shot("v2-fiche-profil", 141.6, 144.1, 1.0, 1.12, top=230, height=1000)
s.text("TA MORPHOLOGIE", 141.7, 120, 76, "#fff", out=144.0)
s.shot("v4-p2-bassins", 144.2, 147.2, 1.0, 1.15, top=350, height=700)
s.chip("la forme de ta hanche change tout", 144.4, 1260, "y", size=44)
s.shot("v4-p2-pli-hanche", 147.3, 150.3, 1.0, 1.12, top=250, height=950)
s.chip("ça pince ? n'insiste pas", 147.5, 1260, "r")
s.shot("v2-a4", 150.3, 152.3, 1.0, 1.12, top=330, height=860)
s.arrow(150.5, 330, 1060, 120, 1060, out=152.0)
s.arrow(150.5, 750, 1060, 960, 1060, out=152.0)
s.chip("écarte les pieds", 150.6, 1260, "y")

# ---- programme
s = new(11)
s.text("LE PROGRAMME", 152.5, 220, 92, RD, out=154.0)
s.row_imgs([("v2-a1", 152.8), ("v2-a2", 153.1), ("v2-a3", 153.4), ("v2-a4", 153.7), ("v2-a6", 154.0)], top=480)
s.text("LA RÉGULARITÉ", 154.4, 1000, 100, Y, out=157.4)
s.shot("v2-p-chrono", 157.5, 159.6, 1.0, 1.15, top=380, height=720, left=140, width=800)
s.chip("3 séances · 10 minutes", 157.7, 1260, "")
for n, (d, w) in enumerate((("LUN", "lundi"), ("MER", "mercredi"), ("VEN", "vendredi"))):
    i = s.nid("d")
    x = 55 + n * 335
    s.raw(f'<div class="rowc" id="{i}" style="left:{x}px;width:300px;top:520px"><span class="chip y" style="font-size:78px;padding:50px 20px 56px;display:block">{d}</span></div>', "",
          f'tl.fromTo("#{i}",{{opacity:0,y:50,scale:.7}},{{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(2)"}},at({r(tw_old(w, 150))}));tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at(162.9));')
s.row_imgs([("v2-a1", 163.0), ("v2-a2", 163.3), ("v2-a3", 163.6), ("v2-a4", 163.9), ("v2-a6", 164.2)], top=620)
s.chip("5 mouvements · 2 tours", 163.1, 1260, "b")
s.shot("v2-a6", 165.4, 166.8, 1.0, 1.08, top=290, height=900)
s.shot("v4-p1-talons-serviette", 166.8, 168.2, 1.0, 1.08, top=250, height=950)
s.shot("v2-a4", 168.2, 170.0, 1.0, 1.08, top=330, height=860)
s.chip("un peu plus bas chaque semaine", 165.6, 1260, "y", size=44)
s.weeks(170.1, 172.8)
s.text("JUGE À 12 SEMAINES", 170.3, 200, 70, "#fff", out=173.6)
s.shot("v3-g-visage-34", 173.8, 178.2, 1.0, 1.1, top=240, height=1000)
s.chip("articulation qui fait mal : stop", 174.2, 1260, "r", size=44)

# ---- barème
s = new(12)
card(s, 179.0, "REFAIS TON TEMPS", "TON TEST", hold=2.0)
s.shot("v2-a4", 181.0, 183.0, 1.0, 1.1, top=330, height=860)
s.chip("reprends ton temps", 181.1, 1260, "y")
s.shot("v4-p2-porte", 183.1, 186.6, 1.0, 1.1, top=300, height=900)
s.chip("< 10 s : versions faciles", 183.3, 1260, "r", size=46)
s.shot("v2-a4", 187.1, 190.4, 1.0, 1.1, top=330, height=860)
s.chip("10-30 s : le programme tel quel", 187.3, 1260, "y", size=46)
s.cut("v2-a6", 190.5, 194.4, tcol=191.5, top=290, height=900)
s.chip("30 s-1 min : + squat lent", 190.7, 1260, "b", size=46)
s.shot("v4-p3-sac", 194.5, 196.3, 1.0, 1.1, top=300, height=900)
s.shot("v4-p3-bras-haut", 196.3, 197.9, 1.0, 1.1, top=300, height=900)
s.chip("> 1 min : positions plus dures", 194.7, 1260, "")
s.text("REPÈRE D'ENTRAÎNEUR", 198.0, 560, 82, "#fff", out=201.2)
s.chip("pas un test médical", 198.4, 760, "y")

# ---- appel à l'action
s = new(13)
s.shot("v4-p3-essuie-sueur", 201.4, 203.1, 1.0, 1.12, top=240, height=1000)
s.text("ÉCRIS TON TEMPS", 201.5, 120, 80, Y, out=203.0)
s.weeks(203.2, 204.4)
s.text("DANS 4 SEMAINES", 203.2, 120, 80, "#fff", out=205.9)
s.shot("v2-a4", 205.8, 208.3, 1.0, 1.1, top=330, height=860)
s.chip("abonne-toi · on compare", 206.3, 1260, "b")

# ---- fin
s = new(14)
s.shot("v2-fiche-face", 208.3, 210.7, 1.0, 1.12, top=230, height=1000)
s.chip("pas plus de force", 208.5, 1260, "")
s.shot("v3-g-pied-sol", 210.7, 213.6, 1.0, 1.12, top=240, height=950)
s.chip("plus d'espace", 211.0, 1260, "y")

# ---- outro CaliBodi
s = newh(M(213.5), D)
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
    style = """.cg { position: absolute; left: 100px; width: 880px; top: 1235px; height: 210px; display: flex; align-items: center; justify-content: center; opacity: 0; }
        .cg p { width: 100%; text-align: center; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 62px; line-height: 1.08; letter-spacing: -.02em;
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
    <title>Squat profond v4</title>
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
