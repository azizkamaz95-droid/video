#!/usr/bin/env python3
"""Format « encre » — pompes : images fixes du personnage CaliBodi sur fond noir + motion design minimal + voix.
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



def M(t):
    return t

_ox = []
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
SFX = []
scenes = []
CHAPTERS = [65.05, 83.05, 99.65, 111.65, 123.05, 148.2, 176.35]
V = lambda n: "v5-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def card(s, t0, kicker, title, hold=1.9, top=700):
    s.wipe(t0 - 0.05)
    s.text(kicker, t0 + 0.3, top, 46, "#fff", out=t0 + hold)
    s.text(title, t0 + 0.4, top + 90, 112 if len(title) < 14 else 88, Y, out=t0 + hold)
    SFX.append(("stamp", t0 + 0.35, -14))


def sh(s, name, a, b, z0=1.0, z1=1.14, **kw):
    kw.setdefault("top", 240)
    kw.setdefault("height", 1000)
    return s.shot(V(name), a, b, z0, z1, **kw)


def bigtxt(s, txt, t, top, size, color="#fff", out=None):
    return s.text(txt, t, top, size, color, out=out)


# ====== 1. ACCROCHE (0 – 11.1)
s = newh(0.0, 11.1)
sh(s, "p-plank", 0.0, 1.15, 1.05, 1.3, fx=.7)
sh(s, "p-bottom", 1.15, 2.1, 1.05, 1.3, fx=.7)
bigtxt(s, "DES MOIS", 0.35, 330, 130, "#fff", out=2.0)
sh(s, "s-tired", 2.1, 3.3, 1.0, 1.12, top=260, height=980)
bigtxt(s, "?", 2.2, 400, 520, Y, out=3.25)
sh(s, "st-flex", 3.3, 4.9, 1.0, 1.12, top=200, height=1020)
bigtxt(s, "FORCE", 3.55, 1020, 190, "#fff", out=4.85)
s.cross(4.2, left=350, top=520, size=380, out=4.85)
sh(s, "p-bottom2", 4.9, 6.7, 1.05, 1.3, fx=.5)
s.chip("tes pompes ne comptent pas", 5.1, 1260, "r")
s.cross(5.4, left=690, top=300, size=240, out=6.6)
sh(s, "t-alarm", 7.3, 8.9, 1.0, 1.12, top=260, height=900)
s.text("3 MIN", 7.45, 130, 170, Y, out=8.85)
sh(s, "rp-bottom", 8.9, 10.2, 1.05, 1.3, fx=.6)
s.chip("lesquelles ? comment les corriger", 9.0, 1260, "y", size=44)
sh(s, "k-check", 10.2, 11.2, 1.0, 1.2, top=300, height=800)
SFX.append(("check", 10.3, -14))

# ====== 2. CALIX : AVANT / APRÈS (11.1 – 27.2)
s = newh(11.1, 27.2)
s.wipe(11.0)
sh(s, "l-calix1", 11.2, 12.5, 0.9, 1.1, top=480, height=500)
SFX.append(("shimmer", 11.25, -16))
sh(s, "sk-front", 12.5, 14.5, 1.0, 1.1, top=220, height=1020)
s.text("AVANT", 12.7, 110, 130, Y, out=14.4)
t_mai = tw("maigrichon")
sh(s, "sk-side", 14.5, t_mai + 1.3, 1.0, 1.12, top=220, height=1020)
s.chip("maigrichon", t_mai, 1260, "")
t_bas = tw("bassin")
sh(s, "sk-shake", t_mai + 1.3, t_bas + 0.1, 1.05, 1.3, fx=.4, top=240, height=980, tremble=3)
t_cou = tw("coudes")
sh(s, "sk-shake", t_bas + 0.1, t_cou - 0.05, 1.05, 1.3, fx=.4, top=240, height=980, tremble=3)
s.chip("le bassin qui tombe", t_bas + 0.1, 1260, "r")
s.arrow(t_bas + 0.3, 640, 420, 640, 640, color="#ED7417", out=t_cou - 0.1)
t_poi = tw("poitrine")
sh(s, "p-front-wide", t_cou - 0.05, t_poi - 0.05, 1.05, 1.3, fx=.5, top=300, height=800)
s.chip("les coudes grands ouverts", t_cou, 1260, "r")
s.arrow(t_cou + 0.2, 330, 780, 120, 780, out=t_poi - 0.1)
s.arrow(t_cou + 0.2, 750, 780, 960, 780, out=t_poi - 0.1)
sh(s, "p-mid", t_poi - 0.05, 21.7, 1.05, 1.3, fx=.6)
s.chip("la poitrine descend à moitié", t_poi, 1260, "r", size=46)
s.wipe(21.7)
t_auj = tw("aujourd'hui")
sh(s, "lv1", t_auj, t_auj + 0.4, 1.0, 1.05, top=230, height=1000)
sh(s, "lv3", t_auj + 0.4, t_auj + 0.8, 1.0, 1.05, top=230, height=1000)
s.text("MAINTENANT", t_auj + 0.05, 110, 100, Y, out=t_auj + 0.75)
sh(s, "st-burst", 23.0, 24.1, 1.0, 1.16, top=210, height=1020)
SFX.append(("impact-montee", 22.6, -14))
sh(s, "p-bottom", 24.1, 25.7, 1.05, 1.3, fx=.55)
s.text("PAS PLUS", 24.2, 130, 130, "#fff", out=25.6)
s.chip("de pompes", 25.0, 1260, "")
sh(s, "p-plank", 25.7, 27.3, 1.05, 1.3, fx=.6)
s.text("DE MEILLEURES", 26.2, 130, 100, Y, out=27.2)
SFX.append(("check", tw("meilleures"), -14))

# ====== 3. L'OFFRE (27.3 – 35.4)
s = newh(27.2, 35.5)
sh(s, "o-notepad", 27.3, 28.7, 1.0, 1.14, top=280, height=900)
s.text("1 TEST", 27.5, 130, 150, Y, out=28.6)
sh(s, "rp-plank", 28.7, 29.6, 1.05, 1.2, fx=.6)
sh(s, "rp-chair-up", 29.6, 30.2, 1.0, 1.15, top=260, height=950)
sh(s, "p-pike", 30.2, 30.8, 1.0, 1.15, top=260, height=950)
s.text("5 VARIANTES", 28.8, 130, 120, Y, out=30.8)
sh(s, "o-calendar", 30.8, 32.0, 1.0, 1.14, top=300, height=800)
s.text("4 SEMAINES", 31.0, 130, 120, Y, out=32.0)
s.wipe(31.85)
s.text("LE MATÉRIEL ?", 32.0, 150, 100, "#fff", out=33.0)
sh(s, "c-shrug", 32.0, 33.0, 1.0, 1.08, top=330, height=900)
t_sol, t_cha, t_poi2 = tw("sol", 32.9), tw("chaise", 33.0), tw("poing", 33.0)
sh(s, "p-plank2", 33.0, t_cha - 0.05, 1.05, 1.3, fx=.6)
s.chip("le sol", t_sol, 1260, "y")
sh(s, "o-chair", t_cha - 0.05, t_poi2 - 0.05, 1.0, 1.14, top=260, height=950)
s.chip("une chaise", t_cha, 1260, "y")
sh(s, "g-fist", t_poi2 - 0.05, 35.6, 1.0, 1.15, top=260, height=950)
s.chip("ton poing", t_poi2, 1260, "y")

# ====== 4. SÉCURITÉ (35.6 – 40.9)
s = newh(35.5, 41.0)
t_poig, t_epa, t_cou2 = tw("poignet"), tw("l'épaule"), tw("coude", 35.6)
sh(s, "g-forearms", 35.6, t_epa - 0.05, 1.0, 1.15, top=260, height=950)
s.chip("poignet", t_poig, 1260, "r")
sh(s, "r-delt", t_epa - 0.05, t_cou2 - 0.05, 1.0, 1.15, top=250, height=980)
s.chip("épaule", t_epa, 1260, "r")
sh(s, "r-triceps", t_cou2 - 0.05, 39.0, 1.0, 1.15, top=250, height=980)
s.chip("coude", t_cou2, 1260, "r")
s.raw('<svg class="ic" id="med" viewBox="0 0 100 100" style="left:340px;top:420px;width:400px;height:400px"><path d="M38 8 H62 V38 H92 V62 H62 V92 H38 V62 H8 V38 H38 Z" fill="#ED7417"/></svg>', "",
      'tl.fromTo("#med",{opacity:0,scale:.3,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.4)"},at(39.05));')
s.text("TON MÉDECIN", 39.3, 900, 120, "#fff")
SFX.append(("pop", 39.05, -14))

# ====== 5. LE TEST (41.0 – 64.5)
s = newh(40.9, 65.0)
card(s, 40.95, "TEST DE DÉPART", "LE TEST", hold=2.0)
sh(s, "g-forearms", 43.4, 45.6, 1.0, 1.15, top=260, height=950)
s.chip("doigts écartés", 44.1, 1260, "y")
s.raw('<svg class="ic" id="sh" viewBox="0 0 1080 300" style="left:0;top:1000px;width:1080px;height:300px"><path d="M300 150 H780 M300 150 L340 110 M300 150 L340 190 M780 150 L740 110 M780 150 L740 190" stroke="#F9AD01" stroke-width="14" stroke-linecap="round" fill="none"/></svg>', "",
      'tl.fromTo("#sh",{opacity:0,scaleX:.5},{opacity:1,scaleX:1,duration:.4,ease:"back.out(2)"},at(43.6));tl.to("#sh",{opacity:0,duration:.15,ease:"none",immediateRender:false},at(45.4));')
s.chip("mains sous les épaules", 43.5, 1260, "")
sh(s, "s-plank-a", 45.6, 47.2, 1.05, 1.3, fx=.5)
s.chip("corps droit comme une planche", 45.8, 1260, "y", size=44)
sh(s, "r-glutes", 47.2, 48.2, 1.0, 1.12, top=250, height=980)
sh(s, "r-abs", 48.2, 49.4, 1.0, 1.12, top=250, height=980)
s.chip("fesses et ventre serrés", 47.4, 1260, "b")
sh(s, "p-bottom", 49.4, 51.0, 1.05, 1.3, fx=.65)
s.chip("poitrine vers le sol", 49.6, 1260, "")
sh(s, "g-fist", 51.0, 52.5, 1.0, 1.15, top=260, height=950)
s.chip("un poing du sol", 51.2, 1260, "y")
sh(s, "p-plank", 52.5, 54.3, 1.05, 1.3, fx=.6)
s.chip("remonte, bras tendus", 52.7, 1260, "b")
s.arrow(53.0, 330, 900, 330, 640, color=Y, out=54.2)
sh(s, "sk-shake", 54.3, 56.8, 1.05, 1.3, fx=.4, top=240, height=980, tremble=3)
s.chip("le bassin tombe ?", 54.5, 1260, "r")
s.cross(55.9, left=690, top=300, size=240, out=56.8)
s.text("STOP", 56.85, 520, 300, "#ED7417", out=58.0)
SFX.append(("thump", 56.85, -12))
sh(s, "fx-anger", 58.0, 59.2, 1.0, 1.1, top=240, height=1000)
s.chip("douleur vive ?", 58.1, 1260, "r")
s.text("TU ARRÊTES", 59.25, 520, 170, "#ED7417", out=60.3)
sh(s, "k-cross", 59.25, 60.4, 1.0, 1.1, top=700, height=500)
sh(s, "o-notepad", 60.4, 62.5, 1.0, 1.14, top=280, height=900)
s.chip("note tes pompes propres", 60.6, 1260, "b")
sh(s, "fx-question", 62.5, 65.1, 1.0, 1.14, top=240, height=1000)
s.chip("tu sauras à la fin", 62.7, 1260, "y")
SFX.append(("battement-lent", 62.5, -18))

# ====== 6. MOUVEMENT 1 : PLANCHE HAUTE (65.1 – 83.0)
s = newh(65.0, 83.1)
card(s, 65.05, "MOUVEMENT 1", "PLANCHE HAUTE", hold=1.9)
sh(s, "p-plank", 67.2, 69.3, 1.05, 1.3, fx=.6)
s.chip("mains sous les épaules", 67.4, 1260, "")
sh(s, "r-glutes", 69.3, 70.3, 1.0, 1.12, top=250, height=980)
s.chip("serre les fesses", 69.4, 1260, "b")
sh(s, "r-abs", 70.3, 71.6, 1.0, 1.12, top=250, height=980)
s.chip("rentre le ventre", 70.5, 1260, "b")
s.text("LE GESTE QUI CHANGE TOUT", 71.65, 560, 76, "#fff", out=73.05)
sh(s, "rp-plank", 73.1, 75.3, 1.05, 1.3, fx=.65)
s.arrow(73.5, 330, 760, 330, 1000, color=Y, out=75.2)
s.chip("pousse le sol", 73.4, 1260, "y")
sh(s, "p-plank2", 75.3, 78.3, 1.05, 1.25, fx=.6)
s.ring(75.4, 77.8, 20, left=790, top=170, size=230)
s.chip("20 s × 3 · repos 1 min", 75.5, 1260, "")
s.text("POURQUOI ?", 78.3, 640, 140, "#fff", out=79.1)
sh(s, "sk-shake", 79.1, 81.0, 1.05, 1.3, fx=.4, top=240, height=980, tremble=3)
s.chip("le bassin tombe ici", 79.3, 1260, "r")
sh(s, "p-bottom2", 81.0, 83.1, 1.05, 1.3, fx=.5)
s.chip("… et dans chaque pompe", 81.2, 1260, "r")

# ====== 7. MOUVEMENT 2 : POMPE INCLINÉE (83.0 – 99.6)
s = newh(83.0, 99.7)
card(s, 83.05, "MOUVEMENT 2", "POMPE INCLINÉE", hold=1.9)
sh(s, "o-chair", 85.3, 86.4, 1.0, 1.14, top=260, height=950)
s.chip("une chaise bien calée", 85.4, 1260, "y")
sh(s, "g-hand-chair", 86.4, 87.6, 1.0, 1.14, top=260, height=950)
sh(s, "rp-chair-down", 87.6, 90.6, 1.0, 1.25, fx=.7, top=250, height=950)
s.chip("poitrine vers la chaise", 87.8, 1260, "")
sh(s, "p-chair-up", 90.6, 92.6, 1.0, 1.15, top=250, height=950)
s.chip("mains hautes = plus facile", 90.8, 1260, "y")
sh(s, "o-chair-wall", 93.1, 94.7, 1.0, 1.12, top=260, height=950) if False else None
sh(s, "p-chair-down", 93.1, 95.2, 1.0, 1.15, top=250, height=950)
s.text("3 × 8–10", 93.2, 130, 140, Y, out=95.1)
sh(s, "p-front-wide", 95.2, 97.1, 1.05, 1.3, fx=.5, top=300, height=800)
s.chip("coudes à 45°", 95.4, 1260, "y")
s.text("45°", 95.5, 130, 200, Y, out=97.0)
sh(s, "r-triceps3", 97.1, 99.7, 1.0, 1.12, top=260, height=950)
s.chip("pas plus ouverts", 97.3, 1260, "r")
s.cross(98.0, left=690, top=300, size=240, out=99.6)

# ====== 8. MOUVEMENT 3 : POMPE LENTE (99.6 – 111.6)
s = newh(99.6, 111.7)
card(s, 99.65, "MOUVEMENT 3", "POMPE LENTE", hold=1.7)
sh(s, "p-mid", 101.9, 104.7, 1.05, 1.3, fx=.6)
s.ring(102.0, 104.6, 3, left=790, top=170, size=230)
s.chip("descends en 3 secondes", 102.1, 1260, "y")
sh(s, "g-fist", 104.7, 105.0, 1.0, 1.1, top=260, height=950)
sh(s, "p-plank", 105.0, 106.5, 1.05, 1.3, fx=.6)
s.chip("tu remontes normalement", 105.1, 1260, "")
sh(s, "p-bottom", 106.5, 108.2, 1.05, 1.3, fx=.65)
s.text("3 × 5", 106.6, 130, 150, Y, out=108.1)
sh(s, "f-yell", 108.2, 109.1, 1.0, 1.12, top=250, height=1000)
s.text("ÇA BRÛLE ?", 108.25, 130, 120, "#fff", out=109.05)
sh(s, "f-smile2", 109.1, 110.0, 1.0, 1.12, top=250, height=1000)
s.chip("normal", 109.2, 1260, "y")
sh(s, "s-plank-b", 110.0, 111.7, 1.05, 1.3, fx=.5)
s.chip("mais le dos reste droit", 110.1, 1260, "b")

# ====== 9. MOUVEMENT 4 : POMPE AVEC PAUSE (111.6 – 123.0)
s = newh(111.6, 123.1)
card(s, 111.65, "MOUVEMENT 4", "POMPE AVEC PAUSE", hold=1.8)
sh(s, "p-mid2", 114.1, 115.6, 1.05, 1.3, fx=.6)
sh(s, "p-bottom2", 115.6, 117.7, 1.05, 1.3, fx=.5)
s.ring(115.7, 117.0, 1, left=790, top=170, size=230)
s.chip("1 seconde d'arrêt en bas", 115.8, 1260, "y")
sh(s, "p-plank3", 117.7, 118.2, 1.05, 1.2, fx=.6)
sh(s, "k-bolt", 118.2, 119.0, 1.0, 1.1, top=300, height=800)
s.cross(118.3, left=690, top=300, size=240, out=119.0)
s.chip("pas de rebond", 118.3, 1260, "r")
sh(s, "p-bottom", 119.0, 120.7, 1.05, 1.3, fx=.65)
s.text("3 × 5", 119.1, 130, 150, Y, out=120.6)
sh(s, "f-sweat", 120.7, 121.6, 1.0, 1.12, top=250, height=1000)
s.text("TROP DUR ?", 120.75, 130, 120, "#fff", out=121.55)
sh(s, "p-chair-down", 121.6, 123.1, 1.0, 1.15, top=250, height=950)
s.chip("fais-la sur la chaise", 121.7, 1260, "y")

# ====== 10. MOUVEMENT 5 : POMPE SCAPULAIRE (123.0 – 137.7)
s = newh(123.0, 137.8)
card(s, 123.05, "MOUVEMENT 5", "POMPE SCAPULAIRE", hold=1.7)
sh(s, "rp-plank", 125.4, 128.6, 1.05, 1.3, fx=.65)
s.chip("bras tendus, coudes bloqués", 125.6, 1260, "y", size=44)
sh(s, "r-pecs2", 128.6, 130.9, 1.0, 1.12, top=250, height=980)
s.arrow(128.9, 540, 880, 540, 1100, color=Y, out=130.8)
s.chip("la poitrine entre les épaules", 128.8, 1260, "", size=44)
sh(s, "r-traps", 130.9, 134.0, 1.0, 1.12, top=250, height=980)
s.chip("pousse le sol, dos rond", 131.1, 1260, "b")
sh(s, "r-lats", 134.0, 135.4, 1.0, 1.12, top=250, height=980)
s.text("2 × 10", 134.1, 130, 150, Y, out=135.3)
sh(s, "r-delt2", 135.4, 137.8, 1.0, 1.15, top=250, height=980)
s.chip("stabilise tes épaules", 135.6, 1260, "y")

# ====== 11. CONSEILS POIGNETS / RESPIRATION (137.7 – 148.2)
s = newh(137.7, 148.3)
sh(s, "g-forearms", 137.7, 139.7, 1.0, 1.15, top=260, height=950)
s.chip("poignets qui font mal ?", 137.9, 1260, "r")
sh(s, "g-hand-chair", 139.7, 141.4, 1.0, 1.15, top=260, height=950)
s.chip("répartis ton poids", 139.9, 1260, "y")
sh(s, "g-pecs-bottom", 141.4, 143.5, 1.0, 1.12, top=260, height=950)
s.chip("doigts écartés", 141.6, 1260, "")
sh(s, "f-open", 143.5, 144.7, 1.0, 1.12, top=250, height=1000)
s.text("RESPIRE", 143.6, 130, 150, Y, out=144.6)
sh(s, "p-bottom", 144.7, 146.2, 1.05, 1.3, fx=.65)
s.chip("tu inspires en descendant", 144.9, 1260, "")
s.arrow(145.0, 330, 760, 330, 980, color=Y, out=146.1)
sh(s, "p-plank", 146.2, 148.3, 1.05, 1.3, fx=.6)
s.chip("tu souffles en remontant", 146.4, 1260, "b")
s.arrow(146.5, 330, 980, 330, 740, color=Y, out=148.2)

# ====== 12. RÉGULARITÉ + CALIBODI (148.2 – 157.3)
s = newh(148.2, 157.4)
s.wipe(148.1)
sh(s, "o-calendar", 148.3, 150.7, 1.0, 1.14, top=300, height=800)
s.text("UNE SEULE CHOSE", 148.4, 130, 100, "#fff", out=150.6)
sh(s, "w-discipline", 150.7, 152.1, 0.95, 1.1, top=450, height=500)
s.text("LA RÉGULARITÉ", 150.8, 1050, 100, Y, out=152.0)
sh(s, "c-think", 152.1, 153.9, 1.0, 1.1, top=330, height=900)
s.chip("mon secret", 152.5, 1260, "y")
t_app = tw("l'application")
s.wipe(154.1)
sh(s, "l-cali3", 154.3, 157.4, 0.9, 1.08, top=330, height=500)
s.raw('<img id="app-ic" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:380px;top:760px;width:320px;height:320px;border-radius:70px;opacity:0" />', "",
      f'tl.fromTo("#app-ic",{{opacity:0,scale:0,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(t_app - 0.1)}));')
SFX.append(("notification", t_app, -14))
s.chip("l'application CaliBodi", t_app + 0.2, 1260, "y")

# ====== 13. PROGRAMME (157.3 – 176.3)
s = newh(157.3, 176.4)
sh(s, "o-calendar", 157.4, 159.7, 1.0, 1.12, top=300, height=800)
s.text("3 SÉANCES · 10 MIN", 157.5, 130, 86, Y, out=159.6)
for n, (d, w) in enumerate((("LUN", "lundi"), ("MER", "mercredi"), ("VEN", "vendredi"))):
    i = s.nid("d")
    x = 55 + n * 335
    s.raw(f'<div class="rowc" id="{i}" style="left:{x}px;width:300px;top:520px"><span class="chip y" style="font-size:78px;padding:50px 20px 56px;display:block">{d}</span></div>', "",
          f'tl.fromTo("#{i}",{{opacity:0,y:50,scale:.7}},{{opacity:1,y:0,scale:1,duration:.32,ease:"back.out(2)"}},at({r(tw(w, 159))}));tl.to("#{i}",{{opacity:0,duration:.15,ease:"none",immediateRender:false}},at(162.1));')
t_pl, t_va, t_po = tw("planche", 162.0), tw("variante", 162.0), tw("pompe", 164.0)
sh(s, "p-plank", 162.2, t_va, 1.05, 1.25, fx=.6)
s.chip("une planche", t_pl, 1260, "")
sh(s, "p-chair-up", t_va, t_po, 1.0, 1.12, top=250, height=950)
s.chip("une variante de ton niveau", t_va, 1260, "y", size=44)
sh(s, "p-mid", t_po, 166.1, 1.05, 1.3, fx=.6)
s.chip("une pompe lente", t_po, 1260, "b")
sh(s, "db5", 166.1, 168.1, 1.0, 1.12, top=450, height=500)
s.text("+1", 166.3, 130, 330, Y, out=168.0)
s.chip("chaque semaine, une répétition de plus", 166.5, 1260, "y", size=40)
s.weeks(168.7, 170.8, top=500)
s.text("DANS 4 SEMAINES", 168.8, 200, 80, "#fff", out=171.2)
sh(s, "p-bottom", 170.8, 171.3, 1.05, 1.2, fx=.6)
s.text("REFAIS LE TEST", 170.85, 200, 80, Y, out=171.3)
sh(s, "f-sweat", 171.3, 175.7, 1.0, 1.12, top=250, height=1000)
s.chip("articulation qui fait mal : stop", 171.6, 1260, "r", size=44)
s.cross(173.8, left=690, top=300, size=240, out=175.6)

# ====== 14. BARÈME (176.3 – 194.4)
s = newh(176.3, 194.5)
card(s, 176.35, "TON RÉSULTAT", "TON NIVEAU", hold=1.5)
t5, t10, t20, t20p = tw("moins", 177), tw("entre", 182), tw("entre", 185), tw("plus", 188)
sh(s, "lv1", 177.9, 179.5, 1.0, 1.06, top=230, height=1000)
s.text("< 5", 178.0, 130, 230, Y, out=179.4)
sh(s, "rp-plank", 179.5, 180.7, 1.05, 1.3, fx=.65)
sh(s, "p-chair-up", 180.7, 182.3, 1.0, 1.15, top=250, height=950)
s.chip("planche + pompe inclinée", 179.7, 1260, "y")
sh(s, "lv3", t10 - 0.05, 183.6, 1.0, 1.06, top=230, height=1000)
s.text("5 – 10", t10, 130, 220, Y, out=183.55)
sh(s, "p-mid", 183.6, 185.5, 1.05, 1.3, fx=.6)
s.chip("+ pompe lente", 183.8, 1260, "b")
sh(s, "lv4", t20 - 0.05, 186.6, 1.0, 1.06, top=230, height=1000)
s.text("10 – 20", t20, 130, 200, Y, out=186.55)
sh(s, "p-bottom2", 186.6, 187.5, 1.05, 1.3, fx=.5)
sh(s, "r-traps2", 187.5, 188.8, 1.0, 1.12, top=250, height=980)
s.chip("pause + scapulaire", 186.8, 1260, "b")
sh(s, "lv6", t20p - 0.05, 190.2, 1.0, 1.08, top=230, height=1000)
s.text("> 20", t20p, 130, 230, Y, out=190.15)
sh(s, "p-feet-chair", 190.2, 191.9, 1.0, 1.15, top=250, height=950)
s.chip("pieds sur une chaise", 190.4, 1260, "y")
sh(s, "c-thumb", 191.9, 194.6, 1.0, 1.08, top=330, height=900)
s.text("REPÈRE D'ENTRAÎNEUR", 192.0, 130, 72, "#fff", out=194.5)
s.chip("pas un test médical", 192.4, 1260, "y")

# ====== 15. APPEL À L'ACTION (194.5 – 208.0)
s = newh(194.5, 208.1)
sh(s, "b-speech", 194.6, 196.8, 1.0, 1.1, top=260, height=950)
s.text("TON NOMBRE", 195.0, 130, 100, Y, out=196.7)
s.chip("en commentaire", 195.2, 1260, "b")
sh(s, "o-calendar", 196.8, 199.0, 1.0, 1.12, top=300, height=800)
s.text("DANS 4 SEMAINES", 196.9, 130, 84, "#fff", out=198.9)
sh(s, "st-double", 199.0, 201.0, 1.0, 1.08, top=230, height=1000)
s.chip("ton nouveau score en dessous", 199.2, 1260, "y", size=44)
sh(s, "c-thumb", 201.0, 202.9, 1.0, 1.1, top=330, height=900)
s.text("ABONNE-TOI", 201.1, 130, 100, Y, out=202.8)
s.chip("on compare ensemble", 201.4, 1260, "b")
sh(s, "p-plank", 203.0, 205.2, 1.05, 1.3, fx=.6)
s.text("PAS PLUS DE POMPES", 203.2, 130, 76, "#fff", out=205.1)
sh(s, "st-burst", 205.2, 208.2, 1.0, 1.14, top=210, height=1020)
s.text("MIEUX LES FAIRE", 205.3, 130, 86, Y, out=208.0)
SFX.append(("thump", 205.3, -12))

# ====== 16. OUTRO (208.1 – fin)
s = newh(208.0, D)
s.wipe(207.95)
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
    <title>Les pompes</title>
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
