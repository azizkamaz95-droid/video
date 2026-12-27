
T = {}
SFX = []
scenes = []
CHAPTERS = [9.6, 17.5, 32.4, 44.6, 66.0]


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


def cut(name, t0, t1, chips=(), texts=(), tint=False, tcol=None, z=(1.0, 1.1), wipe=False, top=250, height=1100, counter=None):
    s = newh(t0, t1)
    if wipe:
        s.wipe(t0 - 0.1)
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
    if counter:
        s.counter(*counter)
    return s



def ttl(s, t=None):
    """titre de série : animé (t) ou fixe pendant l'accroche"""
    h = 'LES 4 MORPHOLOGIES<br><span style="color:#F9AD01">LE TYPE MIXTE</span>'
    if t is not None:
        s.text(h, t, 80, 72, "#fff", out=None)
    else:
        s.raw(f'<div class="t" id="{s.nid("ti")}-x" style="opacity:1;top:80px;font-size:72px">{h}</div>', "")


# ======================= ACCROCHE (avant le générique) 0 – 9.6
s = cut("W1", 0.0, 2.5, chips=[("ectomorphe", 0.3, "b"), ("mésomorphe", 1.0, "y"), ("endomorphe", 1.8, "r")])
ttl(s, 0.9)
s = cut("W2", 2.4, 4.5, chips=[("et si tu n'es aucun des trois ?", 2.6, "r", 42)]); ttl(s)
s = cut("W3", 4.4, 6.3, chips=[("tu es de type mixte ?", 4.7, "y", 46)]); ttl(s)
s = cut("W6", 6.2, 9.7, chips=[("reste jusqu'à la fin", 6.4, "b"), ("3 règles pour t'y retrouver", 7.6, "y", 40)]); ttl(s)
SFX.append(("thump", 2.5, -13)); SFX.append(("pop", 4.5, -13))

# ======================= LES 4 TYPES 9.6 – 17.3
cut("W2", 9.6, 11.8, texts=[("4 TYPES", 9.8, 125, 130, Y, 11.6)], z=(1.0, 1.1))
cut("W1", 11.7, 14.8, chips=[("ectomorphe", 11.9, "b"), ("mésomorphe", 12.9, "y"), ("endomorphe", 13.8, "r")], wipe=True)
cut("W2", 14.7, 17.4, texts=[("4/4", 14.9, 125, 150, Y, 17.2)], chips=[("aujourd'hui : le mixte", 15.1, "y", 44)], wipe=True)
SFX.append(("pop", 14.9, -13))

# ======================= LE MÉLANGE 17.4 – 26.8
cut("A5", 17.4, 19.2, chips=[("un mélange", 17.7, "y")], wipe=True)
cut("A2", 19.1, 20.3, chips=[("épaules d'athlète", 19.4, "b")])
cut("A1", 20.2, 21.6, chips=[("hanches plus rondes", 20.6, "y")])
cut("A3", 21.5, 22.8, chips=[("haut du corps fin", 21.8, "b")], wipe=True)
cut("A4", 22.7, 24.0, chips=[("jambes costaudes", 23.0, "y")])
cut("X1", 23.9, 25.7, chips=[("la plupart des gens", 24.2, "b")], wipe=True)
cut("A6", 25.6, 26.9, chips=[("un mélange", 25.9, "y")])

# ======================= PAS DANS UNE CASE 26.8 – 32.4
cut("X2", 26.8, 28.6, chips=[("pas dans une case", 27.1, "r")], wipe=True)
cut("W5", 28.5, 30.1, chips=[("une bonne nouvelle", 28.9, "y")])
cut("W1", 30.0, 32.5, chips=[("inspire-toi des 3 autres types", 30.3, "y", 40)], wipe=True)

# ======================= LE PIÈGE 32.4 – 40.9
cut("B1", 32.4, 34.1, texts=[("LE PIÈGE", 32.5, 125, 130, "#ED7417", 33.9)], chips=[("le programme d'un autre", 33.0, "r", 42)], wipe=True)
SFX.append(("stamp", 32.6, -12))
cut("B2", 34.0, 36.1, chips=[("tu copies un autre type", 34.4, "r", 44)])
cut("B3", 36.0, 38.0, chips=[("tu changes tout le temps", 36.4, "y", 44)], wipe=True)
cut("B4", 37.9, 40.9, chips=[("tu ne vois rien venir", 38.6, "r", 44)])

# ======================= LA SOLUTION 40.9 – 44.6
cut("B5", 40.9, 42.4, texts=[("LA SOLUTION", 41.0, 125, 120, Y, 42.3)], wipe=True)
cut("B6", 42.3, 43.7, chips=[("un plan fait pour ton corps", 42.5, "y", 42)])
s = newh(43.6, 44.7)
s.wipe(43.5)
s.text("3 RÈGLES", 43.7, 700, 170, Y, out=44.6)
SFX.append(("pop", 43.7, -12))

# ======================= RÈGLE 1 44.6 – 50.1
s = newh(44.6, 49.0)
lclip(s, "miroir", 44.6, 4.4, mstart=1.8)
s.text("1", 44.7, 125, 200, Y, out=49.0)
s.chip("observe-toi", 44.9, 1260, "y")
s.chip("où le gras s'installe ?", 46.1, 1260, "r", size=44)
s.chip("où le muscle répond vite ?", 47.8, 1260, "b", size=42)
SFX.append(("pop", 44.7, -12))
cut("X6", 48.9, 50.2, chips=[("note-le", 49.1, "y")])

# ======================= RÈGLE 2 50.1 – 55.2
cut("C2", 50.1, 51.3, texts=[("2", 50.2, 125, 200, Y, 51.2)], chips=[("entraîne tout le corps", 50.4, "y", 44)], wipe=True)
SFX.append(("pop", 50.2, -12))
cut("D2", 51.2, 52.5, chips=[("tout le corps", 51.4, "b")])
cut("C3", 52.4, 55.3, chips=[("un peu plus de travail", 52.8, "b", 44), ("là où ça répond moins", 53.9, "y", 42)])

# ======================= RÈGLE 3 55.2 – 61.2
cut("C4", 55.2, 56.6, texts=[("3", 55.3, 125, 200, Y, 56.5)], chips=[("mesure chaque mois", 55.6, "y", 44)], wipe=True)
SFX.append(("pop", 55.3, -12))
cut("D3", 56.5, 57.9, chips=[("une photo", 56.8, "b")])
cut("Y4", 57.8, 59.0, chips=[("un tour de taille", 58.0, "y")])
cut("C5", 58.9, 61.3, chips=[("si rien ne bouge", 59.2, "r"), ("change une seule chose", 60.0, "y", 44)], wipe=True)

# ======================= CONCLUSION 61.2 – 66.0
cut("B6", 61.2, 63.8, chips=[("un corps unique", 61.4, "b"), ("un plan sur-mesure", 62.4, "y")], wipe=True)
cut("C6", 63.7, 66.1, chips=[("des repères", 64.1, "b"), ("pas une science exacte", 64.9, "y", 42)])

# ======================= LA SÉRIE ET LA FIN 66.0 – fin
cut("Y6", 66.0, 70.9, texts=[("LA SÉRIE", 66.2, 125, 110, Y, 67.9)], chips=[("merci !", 66.3, "y"), ("ectomorphe", 67.7, "b"), ("mésomorphe", 68.5, "y"), ("endomorphe", 69.4, "r"), ("mixte", 70.15, "b")], wipe=True)
cut("W2", 70.8, 73.2, chips=[("abonne-toi", 71.0, "y"), ("une vidéo chaque jour", 72.0, "b", 42)], wipe=True)
cut("W6", 73.1, 75.9, chips=[("quel est ton type ?", 73.4, "y"), ("écris-le en commentaire", 74.5, "b", 42)])
cut("W3", 75.8, D, texts=[("CALIBODI", 76.3, 125, 150, Y, None)], chips=[("calibodi.com", 77.0, "y")], z=(1.0, 1.12), wipe=True)
SFX.append(("pop", 75.8, -14))
