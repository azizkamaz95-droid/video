
T = {}
SFX = []
scenes = []
CHAPTERS = [10.5, 18.4, 25.9, 32.9, 39.4, 45.4]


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




def bg(s, name):
    s.html.append(f'<img src="assets/pose/{name}.png" alt="" style="position:absolute;left:-73px;top:0;width:1227px;height:2182px;object-fit:cover;filter:blur(30px) brightness(.38) saturate(1.2)" />')


def exo(num, t0, t1, bgname, tt, clip, cstart, cdur, mstart, chips, words=(), wipe=False):
    """un exercice : le clip Flow sur fond flou, numéro en haut, repères à l'écran"""
    s = newh(t0, t1)
    if wipe:
        s.wipe(t0 - 0.1)
    bg(s, bgname)
    lclip(s, clip, cstart, cdur, mstart=mstart, top=420)
    s.text(num, t0 + 0.1, 125, 200, Y, out=t1 - 0.2)
    for txt, ct, kind in chips:
        s.chip(txt, ct, 1260, kind, size=46)
    return s


# ======================= ACCROCHE (avant le générique) 0 – 6.4
cut("SA3", 0.0, 2.3, texts=[("PAS BESOIN DE SALLE", 0.3, 125, 90, Y, 2.1)], chips=[("des abdos chez toi", 1.2, "b")], z=(1.0, 1.1))
cut("SA2", 2.2, 4.3, texts=[("UNE SIMPLE CHAISE", 2.4, 125, 100, Y, 4.1)], z=(1.0, 1.1), wipe=True)
cut("SA6", 4.2, 5.5, texts=[("5 EXERCICES", 4.4, 125, 120, Y, 5.4)], z=(1.0, 1.1), wipe=True)
cut("SA4", 5.4, 6.7, chips=[("chez toi", 5.7, "y")], z=(1.0, 1.1))
SFX.append(("thump", 2.4, -13)); SFX.append(("pop", 4.5, -13))

# ======================= LE PROGRAMME 6.6 – 10.5
cut("SA1", 6.6, 8.7, chips=[("3 séries", 7.45, "y"), ("de 15 répétitions", 8.1, "b")], z=(1.0, 1.1), wipe=True)
cut("SD4", 8.6, 10.6, chips=[("30 secondes de repos", 8.8, "r", 44)], z=(1.0, 1.1))

# ======================= EXERCICE 1 : le bas du ventre
cut("SB3", 10.5, 13.0, texts=[("EXERCICE 1", 10.7, 125, 110, Y, 12.8)], chips=[("le bas du ventre", 11.7, "y")], z=(1.0, 1.1), wipe=True)
exo("1", 13.0, 18.4, "SB1", "", "ex1", 13.0, 5.4, 0.0,
    [("mains sous les fesses", 13.8, "b"), ("monte les jambes", 14.95, "y"), ("descends doucement", 16.85, "b")])

# ======================= EXERCICE 2 : le haut des abdos
cut("SB6", 18.4, 21.0, texts=[("EXERCICE 2", 18.6, 125, 110, Y, 20.8)], chips=[("le haut des abdos", 19.7, "y")], z=(1.0, 1.1), wipe=True)
exo("2", 21.0, 25.9, "SB4", "", "ex2", 21.0, 4.9, 0.0,
    [("jambes sur la chaise", 21.0, "b"), ("décolle les épaules", 22.5, "y"), ("serre", 24.0, "b"), ("redescends", 24.9, "y")])

# ======================= EXERCICE 3 : les côtés
cut("SC3", 25.9, 28.0, texts=[("EXERCICE 3", 26.1, 125, 110, Y, 27.8)], chips=[("les côtés", 27.1, "y")], z=(1.0, 1.1), wipe=True)
exo("3", 28.0, 32.95, "SC1", "", "ex3", 28.0, 4.95, 0.0,
    [("jambes sur la chaise", 28.05, "b"), ("touche ton talon", 29.5, "y"), ("à gauche", 30.95, "b"), ("puis à droite", 31.8, "y")])

# ======================= EXERCICE 4 : le pédalage
cut("SC6", 32.9, 35.1, texts=[("EXERCICE 4", 33.1, 125, 110, Y, 34.9)], chips=[("le pédalage", 34.1, "y")], z=(1.0, 1.1), wipe=True)
exo("4", 35.1, 39.4, "SC4", "", "ex4", 35.1, 4.3, 0.0,
    [("assis au bord de la chaise", 35.15, "b"), ("penche-toi en arrière", 36.7, "y"), ("pédale dans le vide", 38.0, "b")])

# ======================= EXERCICE 5 : le gainage
cut("SD2", 39.4, 41.6, texts=[("EXERCICE 5", 39.6, 125, 110, Y, 41.4)], chips=[("le gainage", 40.6, "y")], z=(1.0, 1.1), wipe=True)
exo("5", 41.6, 45.4, "SD1", "", "ex5", 41.6, 3.8, 3.0,
    [("mains sur la chaise", 41.7, "b"), ("corps bien droit", 42.7, "y"), ("tiens la position", 43.85, "b")])

# ======================= LE SECRET 45.4 – 49.4
cut("SD5", 45.4, 46.5, texts=[("LE SECRET ?", 45.5, 125, 120, Y, 46.4)], z=(1.0, 1.1), wipe=True)
SFX.append(("stamp", 45.6, -12))
cut("SD4", 46.4, 49.4, chips=[("ralentis", 46.55, "y"), ("serre les abdos", 47.3, "b"), ("à chaque répétition", 48.2, "y", 44)], z=(1.0, 1.1))

# ======================= LA FIN 49.4 – fin
cut("SD6", 49.4, D, texts=[("CALIBODI", 51.2, 125, 150, Y, None)], chips=[("sauvegarde la vidéo", 49.55, "y", 44), ("calibodi.com", 52.0, "b")], z=(1.0, 1.12), wipe=True)
SFX.append(("pop", 49.4, -14))
