
T = {"outro": 78.4}
SFX = []
scenes = []
CHAPTERS = [17.3, 29.3, 49.6, 58.1, 71.1]
V = lambda n: n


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


# 1. ACCROCHE 0 – 7.4
s = seq(0.0, 7.4, [("v14-n1-gains", 2.9), ("v14-n1-epaules", 5.6), ("v14-n1-vtaper", 7.4)])
s.chip("du muscle presque sans effort", 0.3, 1260, "y", size=44)
s.chip("tes épaules s'élargissent", 3.2, 1260, "b")
s.text("MÉSOMORPHE ?", 6.0, 130, 120, Y, out=7.3)
SFX.append(("impact-montee", 5.6, -15))

# 2. ANNONCE DES 4 TYPES 7.4 – 17.3
s = newh(7.4, 17.3)
s.wipe(7.3)
sh(s, "v14-n4-quatre", 7.4, 12.8, 1.0, 1.12, top=300)
s.text("4 TYPES DE MORPHOLOGIE", 7.5, 130, 70, Y, out=12.6)
s.chip("l'ectomorphe", tw("l'ectomorphe,", 9.0), 1260, "", out=tw("l'ectomorphe,", 9.0) + 1.2)
s.chip("l'endomorphe", tw("l'endomorphe", 9.0), 1260, "b", out=tw("l'endomorphe", 9.0) + 1.0)
s.chip("le type mixte", tw("type", 11.0), 1260, "y", out=12.7)
sh(s, "v14-n2-sablier", 12.8, 14.4, 1.0, 1.1, top=300)
s.chip("hier : le premier", 13.0, 1260, "")
sh(s, "v15-f-aube", 14.4, 16.1, 1.0, 1.12, top=300)
s.text("2", 14.5, 330, 520, "#fff", out=16.0)
s.chip("aujourd'hui, le deuxième", 14.6, 1260, "y")
sh(s, "v15-o-feu", 16.1, 17.4, 1.0, 1.12, top=450, height=500)
s.text("MÉSOMORPHE", 16.2, 130, 100, Y, out=17.3)
SFX.append(("check", 14.5, -16))

# 3. LE CORPS ATHLÉTIQUE 17.3 – 25.1
s = newh(17.3, 25.1)
s.wipe(17.2)
sh(s, "v15-m-abdos", 17.4, 19.7, 1.0, 1.14, top=300)
s.chip("le corps athlétique", 17.6, 1260, "y")
sh(s, "v15-m-epaules", 19.7, 20.7, 1.0, 1.12, top=300)
s.chip("épaules larges", 19.9, 1260, "b")
sh(s, "v15-m-dos", 20.7, 21.8, 1.0, 1.12, top=300)
s.chip("taille plus fine", 20.9, 1260, "")
sh(s, "v14-n1-os", 21.8, 23.3, 1.0, 1.12, top=300)
s.chip("ossature solide", 22.0, 1260, "y")
sh(s, "v15-m-bras", 23.3, 25.2, 1.0, 1.14, top=300)
s.chip("des muscles qui se dessinent vite", 23.5, 1260, "r", size=42)

# 4. LE RESSORT 25.1 – 29.3
s = newh(25.1, 29.3)
sh(s, "v14-n1-ressort", 25.1, 27.4, 1.0, 1.12, top=300)
s.text("COMME UN RESSORT", 25.3, 130, 80, Y, out=27.3)
sh(s, "v15-m-pecs", 27.4, 29.4, 1.0, 1.12, top=300)
s.chip("tu pousses, il construit", 27.6, 1260, "b")
SFX.append(("thump", 27.5, -14))

# 5. LA RAISON 29.3 – 37.1
s = newh(29.3, 37.1)
s.wipe(29.2)
s.text("LA RAISON ?", 29.4, 130, 140, Y, out=30.4)
sh(s, "v14-n2-reaction", 30.4, 34.2, 1.0, 1.12, top=300)
s.chip("ton corps réagit vite", 30.8, 1260, "y")
sh(s, "v14-n2-trois", 34.2, 37.2, 1.0, 1.12, top=300)
s.chip("des progrès plus tôt que les autres", 34.5, 1260, "b", size=42)

# 6. L'ILLUSION ET LE GRAS 37.1 – 44.8
s = newh(37.1, 44.8)
s.wipe(37.0)
sh(s, "v14-n2-fleche", 37.1, 41.1, 1.0, 1.12, top=300)
s.chip("quand tout vient facilement…", 37.4, 1260, "y")
s.chip("…on croit qu'on n'a pas besoin de méthode", 39.4, 1260, "r", size=38)
sh(s, "v14-n2-gras", 41.1, 44.8, 1.0, 1.12, top=300)
s.chip("le gras revient aussi vite", 41.4, 1260, "r")

# 7. LE CARACTÈRE 44.8 – 49.6
s = newh(44.8, 49.6)
sh(s, "v14-n2-rival", 44.8, 49.6, 1.0, 1.12, top=300)
s.chip("compétitif, énergique", 45.0, 1260, "y")
s.chip("tu aimes relever des défis", 47.4, 1260, "b")

# 8. LE PIÈGE 49.6 – 58.1
s = newh(49.6, 58.1)
s.wipe(49.5)
sh(s, "v15-o-rouge", 49.6, 50.9, 1.0, 1.12, top=400, height=600)
s.text("LE PIÈGE", 49.8, 130, 150, "#ED7417", out=50.8)
SFX.append(("pop", 49.7, -12))
SFX.append(("battement-lent", 49.7, -20, 3.0))
sh(s, "v14-n3-programmes", 50.9, 55.2, 1.0, 1.12, top=300)
s.chip("tu ne notes rien", 51.2, 1260, "r")
s.chip("tu changes de programme tous les 15 jours", 53.0, 1260, "y", size=38)
sh(s, "v14-n3-plateau", 55.2, 58.2, 1.0, 1.12, top=300)
s.text("TU STAGNES", 55.4, 130, 120, "#fff", out=58.0)
s.chip("sans comprendre pourquoi", 56.2, 1260, "r")

# 9. LES 3 RÈGLES 58.1 – 68.2
s = newh(58.1, 68.2)
s.wipe(58.0)
sh(s, "v15-f-lignes", 58.1, 60.5, 1.0, 1.1, top=300)
s.text("3 RÈGLES", 58.2, 560, 300, Y, out=60.4)
SFX.append(("check", 58.2, -15))
sh(s, "v14-n3-carnet", 60.5, 63.4, 1.0, 1.12, top=300)
s.text("1", 60.6, 130, 260, Y, out=63.3)
s.chip("note tes charges et tes répétitions", 60.9, 1260, "y", size=42)
sh(s, "v14-n3-disques", 63.4, 65.7, 1.0, 1.12, top=300)
s.text("2", 63.5, 130, 260, Y, out=65.6)
s.chip("ajoute un peu de charge", 63.7, 1260, "b")
sh(s, "v14-n3-repas", 65.7, 68.3, 1.0, 1.12, top=300)
s.text("3", 65.8, 130, 260, Y, out=68.2)
s.chip("une alimentation simple et stable", 66.0, 1260, "y", size=42)

# 10. LE PLAN 68.2 – 71.1
s = newh(68.2, 71.1)
s.wipe(68.1)
sh(s, "v14-n3-plan", 68.2, 71.2, 1.0, 1.12, top=300)
s.chip("à toi de lui donner un plan", 68.6, 1260, "y")
SFX.append(("shimmer", 68.4, -18))

# 11. LA SUITE 71.1 – 79.4
s = newh(71.1, 79.4)
s.wipe(71.0)
sh(s, "v14-n4-ombre", 71.1, 74.6, 1.0, 1.12, top=300)
s.text("LE 3E TYPE", 71.3, 130, 110, Y, out=74.4)
s.chip("l'endomorphe", 72.8, 1260, "b")
sh(s, "v14-n4-bras", 74.6, 75.5, 1.0, 1.1, top=300)
s.chip("de la force", 74.8, 1260, "y")
sh(s, "v14-n4-reservoir", 75.5, 78.7, 1.0, 1.12, top=300)
s.chip("mais il stocke l'énergie plus facilement", 75.8, 1260, "b", size=40)
sh(s, "v14-n4-cloche", 78.7, D, 1.0, 1.14, top=300)
s.text("ABONNE-TOI", 78.9, 130, 130, Y)
s.chip("calibodi.com", 79.4, 1260, "y", size=54, keep=True) if False else None
SFX.append(("pop", 78.8, -14))
