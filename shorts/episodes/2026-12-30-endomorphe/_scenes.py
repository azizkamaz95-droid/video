
T = {}
SFX = []
scenes = []
CHAPTERS = [8.1, 19.9, 27.8, 39.2, 50.1]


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


# ======================= ACCROCHE (avant le générique) 0 – 8.1
cut("Q1", 0.0, 1.35, chips=[("tu as de la force", 0.2, "y")], z=(1.0, 1.1))
cut("P3", 1.3, 3.5, chips=[("mais tu stockes vite le gras ?", 1.5, "r", 42)], z=(1.0, 1.1))
cut("P4", 3.4, 5.1, texts=[("ENDOMORPHE ?", 3.6, 125, 110, Y, 5.0)], z=(1.0, 1.1))
cut("V3", 5.0, 6.2, chips=[("reste jusqu'à la fin", 5.1, "b")], z=(1.0, 1.1))
cut("P1", 6.1, 8.3, texts=[("3 RÈGLES", 6.2, 125, 150, Y, 8.1)], z=(1.0, 1.1))
SFX.append(("thump", 3.6, -13))

# ======================= LES 4 TYPES, LE 3E : L'ENDOMORPHE 8.1 – 19.9
cut("T6", 8.1, 10.4, texts=[("4 TYPES", 8.2, 125, 130, Y, 10.2)], z=(1.0, 1.1))
cut("V1", 10.3, 12.1, chips=[("hier : le mésomorphe", 10.5, "b")], z=(1.0, 1.1))
cut("P5", 12.0, 14.6, texts=[("3", 12.2, 125, 200, Y, 14.4)], chips=[("aujourd'hui : l'endomorphe", 12.7, "y", 44)], z=(1.0, 1.1))
SFX.append(("pop", 12.2, -13))
cut("P4", 14.5, 16.3, chips=[("un corps plus rond", 15.2, "y")], z=(1.0, 1.1), wipe=True)
cut("R4", 16.2, 18.1, chips=[("une ossature large", 16.7, "b")], z=(1.0, 1.1))
cut("P6", 18.0, 20.0, chips=[("épaules et hanches costaudes", 18.3, "y", 42)], z=(1.0, 1.1))

# ======================= LA FORCE 19.9 – 25.9 (clip du squat)
s = newh(19.9, 26.0)
lclip(s, "squat", 19.9, 6.1, mstart=0.0)
s.text("TON CORPS EST FAIT POUR LA FORCE", 20.0, 125, 62, Y, out=22.6)
s.chip("tu portes lourd", 22.0, 1260, "y")
s.chip("tu pousses fort", 23.0, 1260, "b")
s.chip("tu prends du muscle", 24.0, 1260, "y")
SFX.append(("thump", 21.5, -14))

# ======================= LE REVERS 25.9 – 39.2
cut("R1", 25.9, 27.9, texts=[("LE REVERS", 26.6, 125, 130, "#ED7417", 27.7)], z=(1.0, 1.12))
SFX.append(("stamp", 26.8, -12))
cut("R2", 27.8, 31.2, chips=[("ton corps stocke l'énergie", 28.0, "y", 44), ("plus facilement", 28.9, "b")], z=(1.0, 1.1))
cut("R3", 31.1, 32.9, chips=[("le gras part plus lentement", 31.3, "r", 42)], z=(1.0, 1.1))
cut("S1", 32.8, 36.5, chips=[("calme, patient, sociable", 33.3, "y", 44)], z=(1.0, 1.1), wipe=True)
cut("S2", 36.4, 37.9, chips=[("tu aimes le confort", 36.6, "b")], z=(1.0, 1.1))
cut("S3", 37.8, 39.3, chips=[("ça se voit dans l'assiette", 38.0, "y", 42)], z=(1.0, 1.1))

# ======================= LE PIÈGE 39.2 – 50.1
cut("S4", 39.2, 41.7, texts=[("LE PIÈGE", 39.3, 125, 130, "#ED7417", 40.5)], chips=[("tu penses que tu n'y peux rien", 40.4, "y", 40)], z=(1.0, 1.1), wipe=True)
cut("S5", 41.6, 43.4, chips=[("un régime extrême", 41.9, "r")], z=(1.0, 1.1))
s = newh(43.3, 44.8)
lclip(s, "choco", 43.3, 1.5, mstart=1.5)
s.chip("tu craques", 43.6, 1260, "r")
cut("T1", 44.7, 45.5, chips=[("tu reprends", 44.8, "y")], z=(1.0, 1.1))
cut("T2", 45.4, 46.3, chips=[("tu abandonnes", 45.5, "r")], z=(1.0, 1.1))
cut("V4", 46.2, 48.6, chips=[("ne lutte pas contre ton corps", 46.5, "y", 42)], z=(1.0, 1.1))
cut("R5", 48.5, 50.2, chips=[("donne-lui un cadre", 49.0, "b")], z=(1.0, 1.1))

# ======================= LES 3 RÈGLES 50.1 – 72.3
s = newh(50.0, 51.2)
s.wipe(49.9)
s.text("3 RÈGLES", 50.1, 700, 170, Y, out=51.1)
SFX.append(("pop", 50.2, -12))
cut("Q3", 51.1, 52.7, texts=[("1", 51.2, 125, 200, Y, 52.6)], chips=[("soulève des charges", 51.6, "y")], z=(1.0, 1.1))
cut("U4", 52.6, 53.8, chips=[("3 fois par semaine", 52.7, "b")], z=(1.0, 1.1))
cut("P2", 53.7, 55.3, chips=[("ta force est ton atout", 53.9, "y")], tint=True, tcol=54.2, z=(1.0, 1.1))
cut("U6", 55.2, 58.2, chips=[("le muscle dépense plus d'énergie", 55.4, "b", 40)], z=(1.0, 1.1))
cut("U1", 58.1, 60.3, texts=[("2", 58.2, 125, 200, Y, 60.1)], chips=[("un petit déficit calorique", 58.8, "y", 42)], z=(1.0, 1.1), wipe=True)
cut("U2", 60.2, 61.6, chips=[("sans régime extrême", 60.4, "b")], z=(1.0, 1.1))
cut("U3", 61.5, 63.8, chips=[("un peu moins que tu dépenses", 61.7, "y", 40)], z=(1.0, 1.1))
cut("T3", 63.7, 66.5, texts=[("3", 63.9, 125, 200, Y, 66.3)], chips=[("bouge chaque jour", 64.6, "y"), ("la marche", 65.9, "b")], z=(1.0, 1.1), wipe=True)
cut("T4", 66.4, 67.3, chips=[("l'escalier", 66.5, "y")], z=(1.0, 1.1))
cut("T5", 67.2, 67.9, chips=[("le vélo", 67.3, "b")], z=(1.0, 1.1))
cut("P4", 67.8, 69.4, chips=[("ton corps n'est pas un défaut", 68.0, "y", 42)], z=(1.0, 1.1), wipe=True)
cut("R6", 69.3, 72.4, chips=[("un moteur puissant", 69.6, "y"), ("un bon réglage", 70.9, "b")], z=(1.0, 1.1))
cut("P5", 72.3, 74.6, chips=[("repères, pas une science exacte", 72.5, "b", 38)], z=(1.0, 1.1))

# ======================= LA SUITE ET LA FIN 74.5 – fin
cut("V2", 74.5, 78.6, texts=[("LE TYPE MIXTE", 75.4, 125, 110, Y, 78.4)], chips=[("la prochaine fois", 74.7, "b")], z=(1.0, 1.1), wipe=True)
cut("P1", 78.5, 80.2, chips=[("abonne-toi", 78.6, "y")], z=(1.0, 1.1))
cut("V3", 80.1, 81.5, chips=[("tu te reconnais ?", 80.3, "y")], z=(1.0, 1.1))
cut("T6", 81.4, 82.9, chips=[("écris ton type en commentaire", 81.5, "b", 40)], z=(1.0, 1.1))
cut("P4", 82.8, D, texts=[("CALIBODI", 84.1, 125, 150, Y, None)], chips=[("calibodi.com", 84.6, "y")], z=(1.0, 1.12))
SFX.append(("pop", 82.8, -14))
