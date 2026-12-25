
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
