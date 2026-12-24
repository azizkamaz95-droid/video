
T = {}
SFX = []
scenes = []
CHAPTERS = [12.7, 20.9, 30.7, 38.6, 49.9]


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def lclip(s, name, t, dur, mstart=0.0, top=330, lbl=None):
    """clip Flow paysage 16:9 plein largeur (dans outer : pas de réduction .88)"""
    i = s.nid("m")
    st = max(0, s.t0 - 0.1)
    s.outer.append(f'<video class="clip" id="{i}" src="assets/clips/{name}.mp4" muted playsinline data-start="{r(t - st)}" data-duration="{r(dur)}" '
                   f'data-media-start="{r(mstart)}" data-track-index="3" style="position:absolute;left:0;top:{top}px;width:1080px;height:608px;object-fit:cover"></video>')
    s.add_js(f'tl.fromTo("#{i}",{{opacity:0}},{{opacity:1,duration:.12,ease:"none"}},at({r(t)}));'
             f'tl.to("#{i}",{{opacity:0,duration:.1,ease:"none",immediateRender:false}},at({r(t + dur - 0.1)}));')


def lstill(s, name, t0, t1, z0=1.0, z1=1.08, top=330):
    i = s.nid("i")
    s.outer.append(f'<img id="{i}" src="assets/pose/{name}.png" alt="" style="position:absolute;left:0;top:{top}px;width:1080px;height:608px;object-fit:cover;opacity:0" />')
    d = max(t1 - t0, 0.3)
    s.add_js(f'tl.fromTo("#{i}",{{opacity:0,scale:{z0}}},{{opacity:1,duration:.1,ease:"none"}},at({r(t0)}));'
             f'tl.fromTo("#{i}",{{scale:{z0}}},{{scale:{z1},duration:{r(d)},ease:"none",immediateRender:false}},at({r(t0)}));'
             f'tl.to("#{i}",{{opacity:0,duration:.08,ease:"none",immediateRender:false}},at({r(t1 - 0.08)}));')


def sq(s, name, a, b, z0=1.0, z1=1.12, **kw):
    kw.setdefault("top", 300)
    kw.setdefault("height", 1000)
    return s.shot(name, a, b, z0, z1, **kw)


# 1. ACCROCHE (avant le générique) 0 – 4.2
s = newh(0.0, 4.2)
sq(s, "gA1", 0.0, 4.2, 1.0, 1.12)
s.text("EXERCICE DE GAINAGE<br>POUR VENTRE PLAT", 0.15, 125, 74, Y, out=4.1)
s.chip("voici ce qu'il faut savoir", 2.8, 1260, "b", size=46)

# 2. 10 MINUTES, AUCUN MATÉRIEL 4.2 – 7.7
s = newh(4.2, 7.8)
sq(s, "gA2", 4.2, 7.8, 1.0, 1.12)
s.chip("10 minutes", 4.5, 1260, "y")
s.chip("aucun matériel", 5.3, 1260, "b")
s.chip("on commence tout de suite", 6.6, 1260, "y", size=44)

# 3. LE PRINCIPE 7.7 – 12.6
s = newh(7.7, 12.7)
s.wipe(7.6)
sq(s, "gB3", 7.7, 12.7, 1.0, 1.1)
s.text("3 EXERCICES", 7.9, 125, 100, Y, out=9.05)
s.text("3 TOURS", 9.1, 125, 100, "#fff", out=12.5)
s.chip("40 s d'effort", 10.0, 1260, "y")
s.chip("20 s de repos", 11.4, 1260, "b")

# 4. EXERCICE 1 : LA PLANCHE 12.7 – 20.9
s = newh(12.7, 17.1)
lclip(s, "f1", 12.7, 4.4)
s.text("EXERCICE 1", 12.8, 125, 120, Y, out=17.0)
s.chip("la planche", 14.1, 1260, "y")
s.chip("avant-bras au sol", 15.1, 1260, "b")
s.chip("coudes sous les épaules", 16.2, 1260, "y", size=44)
SFX.append(("pop", 12.7, -14))
s = newh(17.0, 19.25)
lstill(s, "D1", 17.0, 19.25, 1.0, 1.1)
s.text("EXERCICE 1", 17.1, 125, 120, Y, out=19.15)
s.chip("corps droit", 17.4, 1260, "y")
s.chip("fesses serrées", 18.2, 1260, "b")
s = newh(19.15, 21.0)
lstill(s, "D1b", 19.15, 21.0, 1.0, 1.06)
s.text("ERREUR", 19.25, 125, 130, "#ED7417", out=20.9)
s.cross(19.75, left=390, top=560, size=300, color="#ED7417", out=20.8)
s.chip("le bassin tombe", 19.4, 1260, "r")

# 5. EXERCICE 2 : LA PLANCHE SUR LE CÔTÉ 20.9 – 30.7
s = newh(20.9, 27.1)
lclip(s, "f2", 20.9, 6.2)
s.text("EXERCICE 2", 21.0, 125, 120, Y, out=27.0)
s.chip("la planche sur le côté", 22.3, 1260, "y", size=46)
s.chip("coude au sol", 23.6, 1260, "b")
s.chip("hanches hautes", 24.6, 1260, "y")
s.chip("20 s de chaque côté", 25.7, 1260, "r")
SFX.append(("pop", 20.9, -14))
s = newh(27.0, 30.7)
lclip(s, "f2b", 27.0, 3.7)
s.text("CÔTÉ OPPOSÉ", 27.1, 125, 100, Y, out=28.6)
s.chip("Stuart McGill · spécialiste du dos", 28.4, 1260, "y", size=38)
s.chip("source : Harvard Health", 29.5, 1190, "", size=32)

# 6. EXERCICE 3 : BIRD DOG 30.7 – 38.7
s = newh(30.7, 33.0)
lstill(s, "D3", 30.7, 33.0, 1.0, 1.1)
s.text("EXERCICE 3", 30.8, 125, 120, Y, out=32.9)
s.chip("le bird dog", 32.0, 1260, "y")
SFX.append(("pop", 30.7, -14))
s = newh(32.9, 38.7)
lclip(s, "f3", 32.9, 5.8)
s.text("EXERCICE 3", 33.0, 125, 120, Y, out=38.5)
s.chip("à quatre pattes", 33.2, 1260, "b")
s.chip("bras droit + jambe gauche", 34.2, 1260, "y", size=44)
s.chip("puis l'autre côté", 35.7, 1260, "b")
s.chip("dos bien plat", 37.1, 1260, "y")

# 7. LE DÉTAIL 38.6 – 44.3
s = newh(38.6, 42.5)
s.wipe(38.5)
sq(s, "gA3", 38.6, 42.5, 1.0, 1.12)
s.text("LE DÉTAIL QUI<br>CHANGE TOUT", 38.7, 125, 78, Y, out=40.0)
s.chip("rentre ton ventre", 40.4, 1260, "y")
SFX.append(("check", 38.6, -16))
s = newh(42.4, 44.4)
sq(s, "gA5", 42.4, 44.4, 1.0, 1.12)
s.chip("comme pour fermer un jean", 42.6, 1260, "b", size=44)

# 8. LA SANGLE ET LE GRAS 44.2 – 49.9
s = newh(44.3, 46.6)
s.wipe(44.2)
sq(s, "gA4", 44.3, 46.6, 1.0, 1.12)
s.chip("ta sangle abdominale", 45.4, 1260, "y")
s = newh(46.5, 48.5)
sq(s, "gB1", 46.5, 48.5, 1.0, 1.1)
s.chip("le gras : de la marche", 47.4, 1260, "b", size=46)
s = newh(48.4, 50.0)
sq(s, "gB2", 48.4, 50.0, 1.0, 1.1)
s.chip("et une bonne alimentation", 48.9, 1260, "y", size=44)

# 9. QUESTION ET APPELS 49.9 – fin
s = newh(49.9, 55.1)
s.wipe(49.8)
sq(s, "gB5", 49.9, 55.1, 1.0, 1.1)
s.chip("enregistre la vidéo", 50.1, 1260, "y")
s.text("?", 52.0, 330, 520, Y, out=53.4)
s.chip("combien de secondes ?", 52.1, 1260, "b", size=46)
s.chip("écris ton chiffre en commentaire", 53.5, 1260, "y", size=40)
s = newh(55.0, 56.95)
sq(s, "gA6", 55.0, 56.95, 1.0, 1.12)
s.chip("envoie-la à quelqu'un", 55.2, 1260, "b")
s = newh(56.9, 59.5)
sq(s, "gB4", 56.9, 59.5, 1.0, 1.12)
s.chip("abonne-toi", 57.0, 1260, "y")
s.chip("une vidéo chaque jour", 58.1, 1260, "b", size=46)
SFX.append(("pop", 57.0, -14))
s = newh(59.4, D)
sq(s, "gB6", 59.4, D, 1.0, 1.14)
s.text("CALIBODI", 60.7, 125, 150, Y)
s.chip("calibodi.com", 61.4, 1260, "y", keep=True)
SFX.append(("shimmer", 60.8, -18))
