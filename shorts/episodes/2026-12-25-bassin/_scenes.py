
T = {"outro": 94.3}
SFX = []
scenes = []
CHAPTERS = [12.3, 26.0, 43.0, 80.3, 91.2]
V = lambda n: "v13-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def sh(s, name, a, b, z0=1.0, z1=1.12, **kw):
    kw.setdefault("top", 330)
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


# 1. HOOK : titre derrière le personnage détouré
s = newh(0.0, 4.9)
s.behind("v13-m-hook-cut", "PAS DU GRAS ?", 0.4, 4.9, top=200, height=1250, ty=560, size=235, dx=-430)
s.chip("même quand tu es sec", 0.3, 1260, "y")
SFX.append(("battement-lent", 0.2, -22, 3.0))
SFX.append(("impact-montee", 2.7, -15))
s = newh(4.8, 10.8)
s.clip("p1", 4.8, 6.0, mstart=0.0, top=0)
s.chip("ton bassin", 5.0, 1260, "r")
s.chip("il creuse ton dos, il pousse ton ventre", 7.2, 1260, "y", size=40)
s = newh(10.8, 12.4)
s.wipe(10.7)
sh(s, "a-bassin", 10.9, 12.4, 1.0, 1.15, top=250, height=1000)
s.text("2 MIN / JOUR", 11.0, 130, 110, Y, out=12.2)

# 2. LE TEST (dos au mur : images où il a le dos contre le mur)
s = newh(12.3, 16.7)
sh(s, "a-mur", 12.4, 16.7, 1.0, 1.1, top=250, height=1000)
s.text("LE TEST", 12.5, 130, 150, "#fff", out=14.6)
s.chip("dos au mur · talons à quelques cm", 14.2, 1260, "y", size=42)
s = newh(16.6, 22.5)
sh(s, "a-main", 16.7, 22.4, 1.0, 1.15, top=250, height=1000)
s.chip("main entre le mur et ton dos", 16.9, 1260, "b", size=44)
s.chip("elle passe sans résistance ?", 19.6, 1260, "r")
s = newh(22.4, 26.1)
sh(s, "e-miroir", 22.4, 24.4, 1.0, 1.1, top=330, height=950)
s.chip("cambrure trop forte", 22.6, 1260, "r")
sh(s, "e-fix", 24.4, 26.1, 1.0, 1.1, top=330, height=950)
s.chip("si elle frotte à peine : c'est bon", 24.5, 1260, "b", size=42)
SFX.append(("check", 24.5, -16))

# 3. LA CAUSE
s = seq(26.0, 34.7, [("e-voiture", 28.8), ("e-bureau", 30.9), ("e-levee", 34.7)], wipe=True)
s.text("POURQUOI ?", 26.1, 130, 140, Y, out=27.2)
s.chip("nos journées assis", 28.0, 1260, "y")
s.chip("la hanche reste pliée", 29.2, 1260, "b")
s.chip("ses muscles se raccourcissent", 31.2, 1260, "r", size=42)
s = seq(34.7, 38.9, [("f-fessiers", 36.9), ("f-abdos", 38.9)])
s.chip("fessiers et ventre se relâchent", 35.0, 1260, "y", size=42)
s = newh(38.9, 43.0)
sh(s, "d-idee", 38.9, 43.0, 1.0, 1.12, top=330, height=950)
s.chip("suivre ta progression : calibodi.com", 39.4, 1260, "b", size=38, keep=True)

# 4. L'EXERCICE
s = newh(43.0, 50.4)
s.wipe(42.9)
s.behind("v13-b-position-cut", "HANCHE", 43.3, 50.4, top=300, height=1000, ty=600, size=275, dx=-160, color="#ED7417")
s.text("L'EXERCICE", 43.1, 160, 110, "#fff", out=45.2)
SFX.append(("impact-montee", 43.0, -15))
s.chip("l'étirement de la hanche", 44.0, 1260, "y")
s.chip("presque tout le monde le fait à moitié", 45.6, 1260, "r", size=38)
s.chip("le détail : à la fin", 48.2, 1260, "b")
s = seq(50.4, 55.6, [("g3", 54.3), ("b-position", 55.6)])
s.chip("genou au sol, sur une serviette", 50.6, 1260, "")
s.chip("le buste reste droit", 54.4, 1260, "b")
s = newh(55.6, 58.1)
s.clip("p3", 55.6, 2.5, mstart=0.6, top=0)
s.chip("l'erreur : creuser encore plus", 56.0, 1260, "r")
s = newh(58.0, 60.6)
sh(s, "b-erreur", 58.0, 60.6, 1.0, 1.1, top=250, height=1000)
s.chip("là, tu t'étires à peine", 58.3, 1260, "r")
s.cross(58.5, left=700, top=300, size=240, out=60.4)

# 5. LE SECRET : LA FESSE (titre derrière)
s = newh(60.5, 69.6)
s.behind("v13-b-secret-cut", "LA FESSE", 60.6, 69.6, top=300, height=1000, ty=560, size=265, dx=-330)
s.text("LE SECRET", 60.6, 130, 140, "#fff", out=62.3)
s.chip("serre fort la fesse", 62.6, 1260, "y")
s.chip("rentre le bassin, nombril vers menton", 66.0, 1260, "b", size=40)
SFX.append(("shimmer", 60.6, -18))
s = seq(69.6, 72.9, [("g5", 72.9)])
s.chip("tu sens tirer devant la hanche", 69.8, 1260, "y", size=44)
s = newh(72.9, 75.9)
s.clip("p3", 72.9, 3.0, mstart=3.3, top=0)
s.chip("lève le bras : ça tire plus", 73.1, 1260, "b")
s = seq(75.9, 80.3, [("b-tenue", 78.2), ("b-miroir", 80.3)])
s.ring(76.0, 78.1, 30, left=790, top=170, size=230)
s.chip("30 secondes, puis l'autre côté", 76.2, 1260, "y")
s.chip("2 passages par côté · chaque jour", 78.4, 1260, "b", size=42)

# 6. LE PONT
s = newh(80.3, 86.7)
s.clip("p4", 80.3, 6.4, mstart=0.0, top=0)
s.text("LE PONT FESSIER", 80.5, 130, 100, Y, out=82.4)
s.chip("2 fois par semaine · 10 répétitions", 82.6, 1260, "y", size=42)
s.chip("serre bien en haut", 85.0, 1260, "b")
s = seq(86.7, 91.2, [("c-alerte", 91.2)], wipe=True)
s.chip("douleur vive ? jambe ? tu arrêtes", 87.0, 1260, "r", size=42)
s.text("MÉDECIN", 88.4, 130, 150, "#fff", out=91.0)
SFX.append(("pop", 86.9, -14))

# 7. LA CONCLUSION
s = newh(91.2, 93.8)
s.clip("p5", 91.2, 2.6, mstart=3.2, top=0)
s.chip("pas toujours du gras", 91.6, 1260, "y")
s = newh(93.7, D)
s.behind("v13-m-fin-cut", "BASSIN", 93.8, D, top=200, height=1250, ty=560, size=290, dx=-120, color="#F9AD01")
s.chip("souvent une question de bassin", 94.0, 1260, "b", size=42)
s.chip("calibodi.com", 95.3, 1090, "y", size=50, keep=True) if False else None
SFX.append(("shimmer", 93.9, -16))
