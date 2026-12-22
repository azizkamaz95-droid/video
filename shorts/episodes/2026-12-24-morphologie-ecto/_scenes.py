
T = {"outro": 76.9}
SFX = []
scenes = []
CHAPTERS = [6.0, 15.6, 41.7, 53.9, 60.1, 71.6]
V = lambda n: "v11-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def sh(s, name, a, b, z0=1.0, z1=1.12, **kw):
    kw.setdefault("top", 300)
    kw.setdefault("height", 1000)
    return s.shot(V(name), a, b, z0, z1, **kw)


def seq(t0, t1, items, wipe=False):
    s = newh(t0, t1)
    if wipe:
        s.wipe(t0 - 0.1)
    a = t0
    for k, (name, b) in enumerate(items):
        z = (1.0, 1.14) if k % 2 == 0 else (1.14, 1.0)
        sh(s, name, a, b, z[0], z[1])
        a = b
    return s


# 1. accroche
s = seq(0.0, 6.0, [("m1-montagne", 2.0), ("m1-banquet", 3.4), ("m1-balance", 6.0)])
s.text("SANS PRENDRE UN KILO ?", 3.5, 130, 80, "#fff", out=5.8)
SFX.append(("battement-lent", 0.3, -22, 3.0))

# 2. les 4 types
s = seq(6.0, 13.8, [("m1-quatre", 13.8)], wipe=True)
s.text("4 TYPES DE MORPHOLOGIE", 6.2, 130, 70, Y, out=13.6)
for nmw, key, kind in (("MÉSOMORPHE", "mésomorphe,", "y"), ("ENDOMORPHE", "l'endomorphe", "b"), ("TYPE MIXTE", "mixte.", "")):
    s.chip(nmw, tw(key, 8.0), 1260, kind, out=tw(key, 8.0) + 1.3)
s.chip("on commence par toi", tw("tien:", 11.0) - 0.9, 1260, "r")

# 3. ectomorphe
s = seq(13.8, 15.6, [("k-perso", 15.6)], wipe=True)
s.text("ECTOMORPHE", 13.9, 130, 130, Y, out=15.5)
SFX.append(("impact-montee", 13.3, -14))
seq(15.6, 22.6, [("k-pates", 18.5), ("m1-moteur", 22.6)])
seq(22.6, 29.5, [("m2-os", 25.0), ("m2-longs", 27.2), ("m2-poignet", 29.5)])
s = seq(29.5, 34.7, [("k-agite", 32.0), ("m1-energie", 34.7)])
s.chip("même assis, tu brûles de l'énergie", 29.8, 1260, "y", size=44)
s = seq(34.7, 41.7, [("m2-course", 38.5), ("m1-moteur", 41.7)], wipe=True)
s.text("LA RAISON ?", 34.8, 130, 140, Y, out=35.6)
s.chip("le surplus part en chaleur", 36.2, 1260, "b")

# 4. le ressenti
s = seq(41.7, 47.8, [("m3-foule", 44.7), ("m3-invisible", 47.8)], wipe=True)
s.chip("invisible devant le miroir", 45.0, 1260, "r")
s = seq(47.8, 53.9, [("m2-esprit", 53.9)])
s.chip("vif, curieux", 48.2, 1260, "y")
s = seq(53.9, 60.1, [("m3-piege", 55.3), ("m3-mensonge", 57.6), ("m3-repas", 60.1)], wipe=True)
s.text("LE PIÈGE", 54.0, 130, 140, "#ED7417", out=55.2)
SFX.append(("pop", 55.3, -12))
s.chip("tu sautes des repas", 58.2, 1260, "r")

# 5. les 3 règles
s = seq(60.1, 67.8, [("m4-lourd", 63.0), ("m4-repas", 65.5), ("m4-sommeil", 67.8)], wipe=True)
s.chip("1 · soulève lourd, 3 fois par semaine", 60.3, 1260, "y", size=42)
s.chip("2 · un vrai repas en plus", 63.2, 1260, "b")
s.chip("3 · dors vraiment", 65.7, 1260, "y")
SFX.append(("check", 60.1, -16))
s = seq(67.8, 71.6, [("m4-briques", 71.6)])
s.text("LES MATÉRIAUX", 68.0, 130, 100, Y, out=71.4)
SFX.append(("shimmer", 67.9, -18))

# 6. la suite
s = seq(71.6, 76.7, [("m4-teaser", 76.7)], wipe=True)
s.text("MÉSOMORPHE ?", 72.0, 130, 110, Y, out=76.5)
s.chip("prochaine vidéo", 73.5, 1260, "b")
SFX.append(("battement-lent", 72.0, -22, 4.0))
s = newh(76.7, D)
sh(s, "m4-transfo", 76.7, D, 1.0, 1.1)
s.text("ABONNE-TOI", 76.9, 130, 130, Y)
s.chip("calibodi.com", 77.6, 1260, "y", size=60, keep=True)
SFX.append(("pop", 76.8, -14))
