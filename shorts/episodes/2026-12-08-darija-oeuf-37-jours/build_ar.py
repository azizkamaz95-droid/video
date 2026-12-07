#!/usr/bin/env python3
"""Darija short (no CaliBodi branding): full-bleed graded footage / photos, whip-zoom-flash transitions, big RTL Arabic captions
(two-three words, active word in yellow), info slides, story-style progress bar.
usage: build_ar.py     Writes index.html and compositions/* from shotlist.py and assets/voice/words.json."""
import json
import os
import re
import subprocess
import sys
import unicodedata

EP = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, EP)
import shotlist  # noqa: E402

W, H = 1080, 1920
words = json.load(open(os.path.join(EP, "assets/voice/words.json")))
FULL = round(words["duration"] + 0.05, 2)
D = FULL
WORDS = words["words"]
SHOTS, TRANS, KW, CHAPTERS = shotlist.SHOTS, shotlist.TRANS, shotlist.KW, shotlist.CHAPTERS
YEL, DARK = "#FFC93C", "#141414"
X = 0.06
FONTS = """        @font-face { font-family: "Cairo"; src: url("assets/fonts/Cairo-700.ttf") format("truetype"); font-weight: 700; font-style: normal; font-display: block; }
        @font-face { font-family: "Cairo"; src: url("assets/fonts/Cairo-900.ttf") format("truetype"); font-weight: 900; font-style: normal; font-display: block; }"""


def r(x):
    return round(x, 3)


def norm(w):
    s = unicodedata.normalize("NFKD", w)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^ء-ي0-9]", "", s)


KWN = {norm(k) for k in KW}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def sub(cid, dur, style, body, js):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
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


BASE_CSS = """        .big, .lab, .ic { position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Cairo", sans-serif; font-weight: 900; line-height: 1.1; white-space: nowrap; direction: rtl; }
        .big { color: #FFC93C; text-shadow: 0 16px 60px rgba(0,0,0,.75), 0 3px 0 rgba(0,0,0,.35); }
        .lab { display: flex; justify-content: center; }
        .lab span { display: inline-block; padding: .04em .32em .12em; border-radius: .18em; background: #FFC93C; color: #141414; box-shadow: 0 18px 40px rgba(0,0,0,.5); }
        .lab.white span { background: #fff; }
        .ic svg { filter: drop-shadow(0 14px 30px rgba(0,0,0,.6)); }
        .shot { position: absolute; inset: 0; overflow: hidden; background: #000; }
        .kb { position: absolute; inset: 0; }
        .kb video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
        .shade { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.38) 0%, rgba(0,0,0,0) 32%, rgba(0,0,0,0) 52%, rgba(0,0,0,.6) 100%); }"""

THUMB = ('<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#FFC93C" stroke="#141414" stroke-width="1.1" stroke-linejoin="round" '
         'd="M2 10.5h4.2v10H2zM7.6 20.5h8.6a2.2 2.2 0 0 0 2.1-1.6l1.9-6.6a2 2 0 0 0-1.9-2.6h-4.6l.8-3.8a1.7 1.7 0 0 0-1.7-2l-.4 0a1.5 1.5 0 0 0-1.3.8L7.6 10.5z"/></svg>')
BELL = ('<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#FFC93C" stroke="#141414" stroke-width="1.1" stroke-linejoin="round" '
        'd="M12 2.5a1.6 1.6 0 0 1 1.6 1.6v.6a6.4 6.4 0 0 1 4.8 6.2v4.3l1.9 2.7v.9H3.7v-.9l1.9-2.7v-4.3a6.4 6.4 0 0 1 4.8-6.2v-.6A1.6 1.6 0 0 1 12 2.5zM9.6 19.5h4.8a2.4 2.4 0 0 1-4.8 0z"/></svg>')


def overlay(sid, k, o, start):
    oid = f"{sid}-o{k}"
    t = max(0, o["at"] - start)
    hold = o.get("hold", 2.0)
    if o["kind"] == "big":
        html = f'<div class="big" id="{oid}" style="top:{o["y"]}px;font-size:{o["size"]}px">{esc(o["text"])}</div>'
    elif o["kind"] == "lab":
        cls = "lab white" if o.get("white") else "lab"
        html = f'<div class="{cls}" id="{oid}" style="top:{o["y"]}px;font-size:{o["size"]}px"><span>{esc(o["text"])}</span></div>'
    else:
        svg = (THUMB if o["text"] == "like" else BELL).format(s=o["size"])
        html = f'<div class="ic" id="{oid}" style="top:{o["y"]}px">{svg}</div>'
    js = [f'tl.fromTo("#{oid}",{{scale:2.2,opacity:0,rotation:-7}},{{scale:1,opacity:1,rotation:-2,duration:.26,ease:"back.out(2.2)"}},{r(t)});',
          f'tl.fromTo("#{oid}",{{rotation:-2}},{{rotation:2,duration:.9,ease:"sine.inOut",yoyo:true,repeat:{max(1, int(hold / 0.9))},immediateRender:false}},{r(t + 0.3)});',
          f'tl.fromTo("#{oid}",{{opacity:1}},{{opacity:0,y:-60,duration:.22,ease:"power2.in",immediateRender:false}},{r(t + hold)});']
    return html, js


def build_shot(k, s):
    sid = f"s{k + 1}"
    a, b = s["t0"], s["t1"]
    start = max(0, a - X)
    end = min(D, b + X) if k < len(SHOTS) - 1 else D
    dur = end - start
    trans = TRANS[k]
    js = [f"const at=(t)=>+Math.max(0,t-{r(start)}).toFixed(3);"]
    s0, s1 = (1.0, 1.1) if k % 2 == 0 else (1.1, 1.0)
    js.append(f'tl.fromTo("#{sid}-kb",{{scale:{s0}}},{{scale:{s1},duration:{r(dur)},ease:"none"}},0);')
    if trans == "whip":
        js.append(f'tl.fromTo("#{sid}",{{x:-520,filter:"blur(22px)"}},{{x:0,filter:"blur(0px)",duration:.24,ease:"power3.out"}},0);')
    elif trans == "zoom":
        js.append(f'tl.fromTo("#{sid}",{{scale:.55,opacity:0,filter:"blur(18px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.26,ease:"power3.out"}},0);')
    elif trans == "flash":
        js.append(f'tl.fromTo("#{sid}",{{scale:1.25,filter:"brightness(3) blur(10px)"}},{{scale:1,filter:"brightness(1) blur(0px)",duration:.3,ease:"power2.out"}},0);')
    if k < len(SHOTS) - 1:
        nxt = TRANS[k + 1]
        t_out = r(b - X - start)
        if nxt == "whip":
            js.append(f'tl.fromTo("#{sid}",{{x:0,filter:"blur(0px)"}},{{x:520,filter:"blur(22px)",duration:.12,ease:"power3.in",immediateRender:false}},{t_out});')
        elif nxt == "zoom":
            js.append(f'tl.fromTo("#{sid}",{{scale:1,filter:"blur(0px)"}},{{scale:1.8,filter:"blur(18px)",duration:.12,ease:"power3.in",immediateRender:false}},{t_out});')
        elif nxt == "flash":
            js.append(f'tl.fromTo("#{sid}",{{filter:"brightness(1)"}},{{filter:"brightness(3)",duration:.12,ease:"power2.in",immediateRender:false}},{t_out});')
    acc_html = ""
    for i, o in enumerate(s["ov"]):
        h, j = overlay(sid, i, o, start)
        acc_html += h
        js += j
    body = (f'        <div class="shot" id="{sid}"><div class="kb" id="{sid}-kb">'
            f'<video id="{sid}-v" class="clip" src="assets/clips/{sid}.mp4" muted playsinline data-start="0" data-duration="{r(dur)}" data-track-index="1"></video>'
            f'</div><div class="shade"></div>{acc_html}</div>')
    return start, dur, sub(sid, dur, BASE_CSS, body, "\n".join("            " + j for j in js))


def build_captions():
    groups, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(w)
        nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
        chars = sum(len(x["word"]) + 1 for x in cur)
        gap = (nxt["start"] - w["end"]) if nxt else 0
        if not nxt or w["word"][-1] in "،,.؟?:!…" or len(cur) >= 3 or gap > 0.3 or (nxt and chars + len(nxt["word"]) > 17):
            groups.append(cur)
            cur = []
    html, js = [], []
    for g, grp in enumerate(groups):
        t0 = grp[0]["start"] - 0.03
        t1 = min(groups[g + 1][0]["start"] - 0.03 if g + 1 < len(groups) else D - 0.05, grp[-1]["end"] + 0.55)
        spans = " ".join(f'<span class="cw{" kw" if norm(w["word"]) in KWN else ""}" id="cw{w["i"]}">{esc(w["word"])}</span>' for w in grp)
        html.append(f'<div class="cg" id="cg{g}"><p>{spans}</p></div>')
        js.append(f'tl.set("#cg{g}",{{opacity:1}},{r(t0)});tl.fromTo("#cg{g}",{{scale:.75,y:30}},{{scale:1,y:0,duration:.16,ease:"back.out(3)",immediateRender:false}},{r(t0)});tl.set("#cg{g}",{{opacity:0}},{r(t1)});')
        for w in grp:
            js.append(f'tl.fromTo("#cw{w["i"]}",{{color:"#FFFFFF",scale:1}},{{color:"{YEL}",scale:1.1,duration:.06,ease:"power2.out",immediateRender:false}},{r(w["start"])});')
            js.append(f'tl.fromTo("#cw{w["i"]}",{{scale:1.1}},{{scale:1,duration:.18,ease:"back.out(2)",immediateRender:false}},{r(w["start"] + 0.06)});')
            if norm(w["word"]) not in KWN:
                nx = next((x for x in WORDS if x["i"] == w["i"] + 1), None)
                if nx and nx["i"] in [x["i"] for x in grp]:
                    js.append(f'tl.fromTo("#cw{w["i"]}",{{color:"{YEL}"}},{{color:"#FFFFFF",duration:.05,ease:"none",immediateRender:false}},{r(nx["start"])});')
    style = """        .cg { position: absolute; left: 50px; width: 980px; top: 1130px; height: 300px; display: flex; align-items: center; justify-content: center; opacity: 0; direction: rtl; }
        .cg p { width: 100%; text-align: center; direction: rtl; font-family: "Cairo", sans-serif; font-weight: 900; font-size: 104px; line-height: 1.25;
                color: #fff; -webkit-text-stroke: 9px #141414; paint-order: stroke fill; text-shadow: 0 10px 34px rgba(0,0,0,.65); }
        .cw { display: inline-block; margin: 0 .08em; color: #fff; }"""
    return sub("captions", D, style, '        <div id="capwrap">' + "".join(html) + "</div>", "\n".join("            " + j for j in js)), len(groups)


def build_hud():
    notches = "".join(f'<i style="left:{c / FULL * 100:.2f}%"></i>' for c in CHAPTERS[1:])
    body = f'        <div id="pb"><div id="pb-fill"></div>{notches}</div>'
    style = """        #pb { position: absolute; left: 40px; right: 40px; top: 46px; height: 10px; border-radius: 5px; background: rgba(255,255,255,.28); overflow: hidden; direction: ltr; }
        #pb-fill { position: absolute; inset: 0; background: #FFC93C; transform-origin: 0% 50%; }
        #pb i { position: absolute; top: 0; width: 6px; height: 10px; background: rgba(20,20,20,.7); }"""
    js = [f'tl.fromTo("#pb-fill",{{scaleX:0}},{{scaleX:{r(D / FULL)},duration:{r(D)},ease:"none"}},0);']
    return sub("hud", D, style, body, "\n".join("            " + j for j in js))


def build_fx():
    js = [f'const gp={{f:0}};tl.fromTo(gp,{{f:0}},{{f:{int(D * 12)},duration:{r(D)},ease:"none",onUpdate:()=>{{const k=Math.floor(gp.f);'
          f'document.getElementById("fx-grain").style.backgroundPosition=((k*7919)%512)+"px "+((k*104729)%512)+"px";}}}},0);']
    style = "        #fx-grain { position: absolute; inset: 0; background: url(assets/fx/grain.png) repeat; background-size: 512px 512px; opacity: .06; mix-blend-mode: overlay; }"
    return sub("fx", D, style, '        <div id="fx-grain"></div>', "\n".join("            " + j for j in js))


os.makedirs(os.path.join(EP, "compositions/scenes"), exist_ok=True)
hosts = []
for k, s in enumerate(SHOTS):
    start, dur, html = build_shot(k, s)
    open(os.path.join(EP, f"compositions/scenes/s{k + 1}.html"), "w").write(html)
    hosts.append(f'<div id="el-s{k + 1}" data-composition-id="s{k + 1}" data-composition-src="compositions/scenes/s{k + 1}.html" data-start="{r(start)}" '
                 f'data-duration="{r(dur)}" data-track-index="{1 + k % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>')
cap, ng = build_captions()
for name, html in (("captions", cap), ("hud", build_hud()), ("fx", build_fx())):
    open(os.path.join(EP, f"compositions/{name}.html"), "w").write(html)
aud = [f'<audio id="voice" src="assets/voice/voice.wav" data-start="0" data-duration="{r(min(D, words["duration"]))}" data-track-index="10" data-volume="1"></audio>']
for n, ti in (("music", 11), ("sfx", 12)):
    if os.path.exists(os.path.join(EP, f"assets/audio/{n}.wav")):
        aud.append(f'<audio id="{n}" src="assets/audio/{n}.wav" data-start="0" data-duration="{r(D)}" data-track-index="{ti}" data-volume="1"></audio>')
PUNCH = getattr(shotlist, "PUNCH", [])
js = []
for t, sc in PUNCH:
    js.append(f'tl.fromTo("#cam",{{scale:1}},{{scale:{sc},duration:.1,ease:"power2.out",immediateRender:false}},{r(t - 0.03)});')
    js.append(f'tl.fromTo("#cam",{{scale:{sc}}},{{scale:1,duration:.6,ease:"power2.inOut",immediateRender:false}},{r(t + 0.1)});')
layer = lambda cid, ti, kind="graphics": (f'<div id="el-{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" '
                                         f'data-duration="{r(D)}" data-track-index="{ti}" data-track-kind="{kind}" data-width="{W}" data-height="{H}"></div>')
index = f"""<!doctype html>
<html lang="ar" dir="rtl" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>البيض المسلوق 37 يوم</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
{FONTS}
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#000; }}
      #root {{ position:relative; width:100%; height:100%; overflow:hidden; background:#000; }}
      #cam {{ position:absolute; inset:0; transform-origin:50% 45%; }}
      [data-composition-id="main"] div[data-composition-src] {{ position:absolute; inset:0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(D)}" data-width="{W}" data-height="{H}">
      <div id="cam">
        {(chr(10) + "        ").join(hosts)}
      </div>
      {layer("fx", 3)}
      {layer("captions", 5, "captions")}
      {layer("hud", 6)}
      {(chr(10) + "      ").join(aud)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + "      ").join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(os.path.join(EP, "index.html"), "w").write(index)
print(f"ar built · {D}s · {len(SHOTS)} shots · {ng} caption groups")
GRADE = {"preset": "deep-contrast", "intensity": 0.55, "details": {"vignette": 0.3, "grain": 0.1}}
if "--nograde" not in sys.argv:
    for k in range(len(SHOTS)):
        subprocess.run(["npx", "--yes", "hyperframes@0.8.181", "media-treatment", "--project", EP, "--file", f"compositions/scenes/s{k + 1}.html",
                        "--selector", f"#s{k + 1}-v", "--grading", json.dumps(GRADE), "--apply", "--json"], check=True, capture_output=True)
    print("graded:", len(SHOTS))
