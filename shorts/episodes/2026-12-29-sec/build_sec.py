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

    def clip(self, name, t, dur, mstart=0.0, top=0, out=None):
        """vidéo muette 1080×1920 (clip Google Flow) ; t = temps global de départ"""
        i = self.nid("m")
        st = max(0, self.t0 - 0.1)
        self.html.append(f'<video class="clip" id="{i}" src="assets/clips/{name}.mp4" muted playsinline data-start="{r(t - st)}" data-duration="{r(dur)}" data-media-start="{r(mstart)}" data-track-index="3" style="position:absolute;left:0;top:{top}px;width:1080px;height:1920px;object-fit:cover"></video>')
        self.add_js(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.12,ease:"none"}},at({r(t)}));'
                    f'tl.to("#{i}",{{opacity:0,duration:.12,ease:"none",immediateRender:false}},at({r(out if out else t + dur - 0.12)}));')
        return i

    def behind(self, cut, txt, t0, t1, top=250, height=1000, left=40, width=1000, ty=300, size=300, color="#F9AD01", dx=-380, z0=1.0, z1=1.1, fx=.5, fy=.5, stroke=False):
        """gros titre qui défile DERRIÈRE le personnage détouré (image RGBA)"""
        i = self.nid("b")
        ti = self.nid("g")
        st = "-webkit-text-stroke:6px %s;color:transparent;" % color if stroke else "color:%s;" % color
        self.html.append(f'<div id="{ti}" style="position:absolute;left:0;top:{ty}px;width:2400px;z-index:1;white-space:nowrap;font-family:Montserrat,sans-serif;font-weight:900;font-size:{size}px;line-height:1;letter-spacing:-.03em;text-transform:uppercase;opacity:0;{st}">{txt}</div>')
        self.html.append(f'<img id="{i}" src="assets/pose/{cut}.png" alt="" style="position:absolute;z-index:3;left:{left}px;top:{top}px;width:{width}px;height:{height}px;object-fit:contain;opacity:0;transform-origin:{fx*100:.0f}% {fy*100:.0f}%" />')
        d = max(t1 - t0, 0.3)
        self.add_js(f'tl.fromTo("#{ti}",{{opacity:0,x:260,scale:1.2}},{{opacity:.95,x:0,scale:1,duration:{r(min(d, 0.5))},ease:"power3.out"}},at({r(t0)}));'
                    f'tl.to("#{ti}",{{x:{dx},duration:{r(d)},ease:"none"}},at({r(t0 + 0.3)}));'
                    f'tl.to("#{ti}",{{opacity:0,duration:.18,ease:"none",immediateRender:false}},at({r(t1 - 0.18)}));'
                    f'tl.fromTo("#{i}",{{opacity:0,scale:{z0}}},{{opacity:1,duration:.1,ease:"none"}},at({r(t0)}));'
                    f'tl.fromTo("#{i}",{{scale:{z0}}},{{scale:{z1},duration:{r(d)},ease:"none",immediateRender:false}},at({r(t0)}));'
                    f'tl.to("#{i}",{{opacity:0,duration:.08,ease:"none",immediateRender:false}},at({r(t1 - 0.08)}));')
        return i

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


T = {}
SFX = []
scenes = []
CHAPTERS = [22.1, 34.2, 48.9, 66.4, 73.8]


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def lclip(s, name, t, dur, mstart=0.0, top=380):
    i = s.nid("m")
    st = max(0, s.t0 - 0.1)
    s.outer.append(f'<video class="clip" id="{i}" src="assets/clips/{name}.mp4" muted playsinline data-start="{r(t - st)}" data-duration="{r(dur)}" '
                   f'data-media-start="{r(mstart)}" data-track-index="3" style="position:absolute;left:0;top:{top}px;width:1080px;height:608px;object-fit:cover"></video>')
    s.add_js(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.1,ease:"none"}},at({r(t)}));'
             f'tl.to("#{i}",{{opacity:0,duration:.08,ease:"none",immediateRender:false}},at({r(t + dur - 0.08)}));')


def fxo(s, name, t, dur=0.7, op=.9, z0=1.0, z1=1.35):
    """effet (fond noir) fondu en « screen » par-dessus"""
    i = s.nid("f")
    s.outer.append(f'<img id="{i}" src="assets/pose/{name}.png" alt="" style="position:absolute;left:-60px;top:380px;width:1200px;height:1100px;object-fit:cover;mix-blend-mode:screen;opacity:0;z-index:20;pointer-events:none" />')
    s.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:{z0}}},{{opacity:{op},scale:{z1},duration:{r(dur * .4)},ease:"power2.out"}},at({r(t)}));'
             f'tl.to("#{i}",{{opacity:0,scale:{z1 + .1},duration:{r(dur * .6)},ease:"power1.in",immediateRender:false}},at({r(t + dur * .4)}));')


def cut(name, t0, t1, chips=(), texts=(), tint=False, tcol=None, z=(1.0, 1.1), fx=None, wipe=False, top=300, height=1000, counter=None, cross=None):
    s = newh(t0, t1)
    if wipe:
        s.wipe(t0 - 0.1)
    # fond : la même image, floue, qui remplit tout l'écran
    s.html.append(f'<img src="assets/pose/{name}.png" alt="" style="position:absolute;left:-73px;top:0;width:1227px;height:2182px;object-fit:cover;filter:blur(30px) brightness(.38) saturate(1.2)" />')
    if tint:
        s.pair(name, t0, tcol or t0 + 0.7, out=t1, top=top, height=height)
    else:
        s.shot(name, t0, t1, z[0], z[1], top=top, height=height)
    for c in chips:
        txt, tt, kind = c[0], c[1], c[2]
        size = c[3] if len(c) > 3 else 50
        s.chip(txt, tt, 1260, kind, size=size)
    for tx in texts:
        txt, tt, top_, size, col, out = tx
        s.text(txt, tt, top_, size, col, out=out)
    if fx:
        for f in (fx if isinstance(fx, list) else [fx]):
            fxo(s, f[0], f[1], *(f[2:]))
    if counter:
        s.counter(*counter)
    if cross:
        s.cross(*cross)
    return s


def blank(t0, t1, texts=(), fx=None, chips=()):
    """fond noir + gros texte (numéros, mots-clés)"""
    s = newh(t0, t1)
    for c in chips:
        s.chip(c[0], c[1], 1260, c[2], size=(c[3] if len(c) > 3 else 50))
    for tx in texts:
        s.text(*tx[:6])
    if fx:
        for f in (fx if isinstance(fx, list) else [fx]):
            fxo(s, f[0], f[1], *(f[2:]))
    return s


# ======================= ACCROCHE (avant le générique) 0 – 7.3
cut("A1", 0.0, 1.9, texts=[("DE ÇA…", 0.1, 125, 120, "#fff", 1.8)], z=(1.0, 1.08))
cut("A2", 1.8, 3.4, texts=[("…À ÇA", 1.9, 125, 120, Y, 3.3)], z=(1.12, 1.0), fx=("M2", 1.8, 0.9))
SFX.append(("thump", 1.8, -12))
cut("H6", 3.3, 4.7, chips=[("reste jusqu'à la fin", 3.4, "y")], z=(1.0, 1.08))
cut("K1", 4.6, 5.3, texts=[("2 LEVIERS", 4.7, 125, 110, Y, 5.25)], z=(1.0, 1.1))
cut("K2", 5.2, 5.9, z=(1.0, 1.1))
cut("K4", 5.8, 7.4, texts=[("+ 1 ASTUCE BONUS", 5.9, 125, 80, "#fff", 7.3)], z=(1.0, 1.12), fx=("I3", 5.9, 0.8))
SFX.append(("check", 5.8, -14))

# ======================= UN VENTRE PLAT, DES ABDOS, UN CORPS SEC 7.3 – 11.3
cut("A3", 7.3, 8.5, chips=[("un ventre plat", 7.4, "y")], z=(1.0, 1.1))
cut("G5", 8.4, 10.1, chips=[("des abdos qui se dessinent", 8.7, "b", 44)], tint=True, tcol=9.0, fx=("I6", 8.5, 0.9))
SFX.append(("shimmer", 8.6, -18))
cut("A5", 10.0, 11.4, chips=[("un corps sec", 10.2, "y")], z=(1.0, 1.1))

# ======================= LE FRIGO, LA PRIVATION 11.3 – 18.2
s = newh(11.3, 13.8)
lclip(s, "fridge", 11.3, 2.4, mstart=0.0)
s.chip("le frigo t'appelle", 11.7, 1260, "y")
s.chip("chaque soir", 12.6, 1260, "b")
cut("B2", 13.6, 14.6, chips=[("et tu craques", 13.7, "r")], z=(1.15, 1.0), fx=("I2", 13.7, 0.8))
SFX.append(("thump", 13.7, -13))
cut("B3", 14.5, 16.7, chips=[("tout te priver ?", 14.9, "y")], z=(1.0, 1.1))
cut("B3", 16.6, 18.3, texts=[("FAUX", 16.8, 125, 200, "#ED7417", 18.1)], z=(1.1, 1.14), fx=("M5", 16.6, 0.8), cross=(17.0, 365, 640, 350, "#ED7417", 18.1))
SFX.append(("stamp", 17.5, -10))

# ======================= LES GENS SECS 18.2 – 22.1
cut("L1", 18.2, 20.2, chips=[("les gens secs ne se privent pas", 18.4, "y", 40)], z=(1.0, 1.1))
cut("B4", 20.1, 22.2, chips=[("2 habitudes simples", 20.8, "b")], z=(1.0, 1.1))

# ======================= ÊTRE SEC, C'EST QUOI ? 22.1 – 34.2
cut("K5", 22.1, 24.4, chips=[("être sec, c'est quoi ?", 22.3, "y")], z=(1.0, 1.1), wipe=True)
cut("E2", 24.3, 27.1, chips=[("ta masse grasse", 24.5, "y"), ("la part de gras dans ton poids", 25.5, "b", 40)], z=(1.0, 1.1))
cut("B5", 27.0, 29.7, chips=[("homme moyen", 27.2, "b"), ("source : ACE", 28.9, "", 30)], z=(1.0, 1.1),
    counter=(27.4, 28.9, 0, 20, 130, 220, Y, " %", 29.65))
cut("B6", 29.6, 31.5, chips=[("abdos cachés", 30.8, "r")], z=(1.0, 1.12))
cut("A4", 31.4, 34.3, chips=[("abdos visibles", 31.8, "y")], tint=True, tcol=32.6, texts=[("10 À 15 %", 32.7, 130, 130, Y, 34.0)], fx=("I4", 31.5, 0.8))
SFX.append(("pop", 32.7, -14))

# ======================= LEVIER 1 : L'ASSIETTE 34.2 – 48.8
cut("K1", 34.2, 36.4, texts=[("LEVIER 1", 34.3, 125, 130, Y, 36.2)], chips=[("ton assiette", 35.4, "y")], z=(1.0, 1.1), wipe=True)
cut("E1", 36.3, 38.5, chips=[("mange un peu moins", 36.4, "b"), ("que ce que tu dépenses", 37.4, "y", 44)], z=(1.0, 1.1), fx=("M1", 36.3, 0.6))
cut("E3", 38.4, 40.3, chips=[("ton corps puise dans ses réserves", 38.8, "y", 40)], z=(1.0, 1.1))
cut("E1", 40.2, 41.9, texts=[("DÉFICIT CALORIQUE", 40.3, 130, 90, Y, 41.7)], z=(1.1, 1.14))
cut("J2", 41.8, 43.3, chips=[("il doit rester petit", 42.0, "b")], z=(1.0, 1.1))
cut("E5", 43.2, 45.2, chips=[("trop de privations : tu craques", 43.4, "r", 40)], z=(1.0, 1.1), fx=("I2", 43.2, 0.7))
cut("E4", 45.1, 47.8, chips=[("un petit déficit : tu le tiens", 45.3, "y", 42)], z=(1.0, 1.1))
blank(47.7, 49.0, texts=[("3 ASTUCES", 47.8, 700, 150, Y, 48.9)], fx=("I3", 47.7, 1.0))
SFX.append(("pop", 47.8, -12))

# ======================= ASTUCE 1 : LES BOISSONS 48.9 – 55.5
cut("J1", 48.9, 51.0, texts=[("1", 49.0, 125, 200, Y, 50.8)], chips=[("arrête de boire tes calories", 49.4, "y", 42)], z=(1.0, 1.1))
cut("J1", 50.9, 53.9, chips=[("canette de soda : environ 140 kcal", 51.3, "r", 38)], z=(1.1, 1.14), counter=(51.2, 53.3, 0, 140, 130, 200, "#ED7417", " kcal", 53.8))
cut("C2", 53.8, 55.6, chips=[("de l'eau ou une boisson zéro", 54.0, "b", 40)], z=(1.0, 1.1))

# ======================= ASTUCE 2 : L'ASSIETTE À LA MAIN 55.5 – 60.8
cut("C3", 55.5, 57.5, texts=[("2", 55.6, 125, 200, Y, 57.3)], chips=[("une paume de protéines", 56.2, "y")], z=(1.0, 1.1))
cut("C4", 57.4, 58.5, chips=[("un poing de féculents", 57.5, "b")], z=(1.0, 1.1))
cut("C5", 58.4, 59.8, chips=[("des légumes pour le reste", 58.6, "y", 44)], z=(1.0, 1.1))
cut("J3", 59.7, 61.0, chips=[("ça cale longtemps", 59.9, "b")], z=(1.0, 1.1))

# ======================= ASTUCE 3 : LA TENTATION 60.8 – 66.4
cut("C6", 60.8, 63.3, texts=[("3", 60.9, 125, 200, Y, 63.1)], chips=[("pas de tentation sous la main", 61.6, "r", 40)], z=(1.0, 1.1))
cut("L5", 63.2, 64.8, chips=[("pas de chips dans le placard", 63.4, "y", 40)], z=(1.0, 1.1))
cut("F3", 64.7, 65.6, chips=[("un yaourt nature", 64.8, "b")], z=(1.0, 1.1))
cut("D1", 65.5, 66.6, chips=[("à la place", 65.7, "y")], z=(1.0, 1.1))

# ======================= LEVIER 2 : L'ENTRAÎNEMENT 66.4 – 73.8
cut("K2", 66.4, 67.2, texts=[("LEVIER 2", 66.5, 125, 130, Y, 67.1)], z=(1.0, 1.1), wipe=True)
s = newh(67.0, 71.9)
lclip(s, "deadlift", 67.0, 4.9, mstart=0.0)
s.chip("ton entraînement", 67.7, 1260, "b")
s.chip("soulève des charges", 68.5, 1260, "y")
s.chip("2 à 3 fois par semaine", 69.4, 1260, "b")
fxo(s, "M3", 68.4, 0.9)
SFX.append(("thump", 68.5, -14))
cut("G1", 71.8, 73.0, chips=[("ton corps garde son muscle", 71.9, "y", 42)], tint=True, tcol=72.1, z=(1.0, 1.1))
cut("E6", 72.9, 74.0, chips=[("pendant que le gras part", 73.0, "b", 42)], z=(1.0, 1.1))

# ======================= L'ASTUCE BONUS : MARCHER 73.8 – 80.8
cut("K4", 73.8, 75.5, texts=[("ASTUCE BONUS", 73.9, 125, 100, Y, 75.3)], z=(1.0, 1.1), fx=("I1", 73.8, 0.9), wipe=True)
SFX.append(("shimmer", 73.9, -16))
s = newh(75.4, 77.3)
lclip(s, "stairs", 75.4, 1.9, mstart=0.3)
s.text("MARCHE", 75.5, 125, 140, Y, out=77.2)
s.chip("prends les escaliers", 76.2, 1260, "y")
cut("F5", 77.2, 78.4, chips=[("sors après le repas", 77.4, "b")], z=(1.0, 1.1))
s = newh(78.3, 80.6)
lclip(s, "stairs", 78.3, 2.3, mstart=2.2)
s.chip("ces pas brûlent des calories", 78.7, 1260, "y", size=42)
s.chip("sans que tu y penses", 79.8, 1260, "b")

# ======================= RÉCAP 80.8 – 85.8
cut("K1", 80.7, 81.9, chips=[("une assiette simple", 80.9, "y")], z=(1.0, 1.1), wipe=True)
cut("K2", 81.8, 82.9, chips=[("des charges", 82.0, "b")], z=(1.0, 1.1))
cut("K3", 82.8, 83.7, chips=[("des pas", 82.9, "y")], z=(1.0, 1.1))
cut("A1", 83.6, 85.1, texts=[("DE ÇA…", 83.7, 125, 120, "#fff", 85.0)], z=(1.0, 1.08))
cut("A2", 85.0, 86.0, texts=[("…À ÇA", 85.1, 125, 120, Y, 85.9)], z=(1.12, 1.0), fx=("M2", 85.0, 0.9))
SFX.append(("thump", 85.0, -12))

# ======================= LA QUESTION 85.8 – 90.8
cut("D6", 85.9, 87.3, chips=[("ton plus gros piège ?", 86.1, "y")], z=(1.0, 1.1))
cut("J1", 87.2, 88.0, chips=[("le soda", 87.3, "b")], z=(1.1, 1.0))
cut("D4", 87.9, 88.8, chips=[("les chips", 88.0, "y")], z=(1.1, 1.0))
cut("D5", 88.7, 89.6, chips=[("le grignotage ?", 88.8, "b")], z=(1.1, 1.0))
cut("D6", 89.5, 91.0, chips=[("écris-le en commentaire", 89.8, "y", 44)], z=(1.0, 1.1))

# ======================= FIN 90.8 – fin
cut("F6", 90.9, 92.4, chips=[("enregistre la vidéo", 91.0, "y")], z=(1.0, 1.1), fx=("I6", 90.9, 0.8))
cut("H3", 92.3, 94.9, chips=[("une nouvelle vidéo chaque jour", 92.8, "y", 40)], z=(1.0, 1.1))
cut("A2", 94.8, D, texts=[("CALIBODI", 95.6, 125, 150, Y, None)], chips=[("calibodi.com", 96.3, "y")], z=(1.0, 1.12))
SFX.append(("pop", 94.8, -14))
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
    <title>Sec sans se priver</title>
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
