
T = {"outro": tw("retrouve-nous") - 0.25}
SFX = []
scenes = []
CHAPTERS = [35.1, 49.7, 64.7, 78.2, 98.7, 110.6]
V = lambda n: n if re.match(r"v\d-", n) else "v5-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def sh(s, name, a, b, z0=1.0, z1=1.12, **kw):
    kw.setdefault("top", 240)
    kw.setdefault("height", 1000)
    return s.shot(V(name), a, b, z0, z1, **kw)


def card(s, t0, kicker, title, hold=1.4, top=700):
    s.wipe(t0 - 0.05)
    s.text(kicker, t0 + 0.2, top, 46, "#fff", out=t0 + hold)
    s.text(title, t0 + 0.3, top + 90, 112 if len(title) < 14 else 88, Y, out=t0 + hold)
    SFX.append(("stamp", t0 + 0.25, -14))


# 1. ACCROCHE 0 – 8.2 : clip Flow (Calix de dos) puis bureau
s = newh(0.0, 8.2)
s.clip("c2", 0.0, 7.4, mstart=0.0)
s.chip("tu as mal au bas du dos ?", 0.2, 1260, "r")
s.text("PAS TON DOS ?", 2.2, 130, 130, Y, out=3.7)
s.chip("ce n'est pas lui le problème", 2.0, 1260, "y")
s.text("2 MIN", 4.5, 130, 190, Y, out=7.2)
s.chip("ce qui te fait souffrir", 5.5, 1260, "b")

# 2. LE BUREAU 8.2 – 17.6
s = newh(7.3, 17.6)
s.clip("c1", 7.25, 8.0, mstart=0.0)
s.chip("des heures assis", 8.3, 1260, "")
SFX.append(("impact-montee", 10.4, -14))
s.chip("tu te lèves… aïe", 10.6, 1260, "r")
s.chip("sonneur de cloches de Notre-Dame", 12.7, 1260, "y", size=40)
sh(s, "v8-xq-dos-feu", 15.3, 17.7, 1.0, 1.1, top=250, height=980)
s.chip("ça te dit quelque chose ?", 15.7, 1260, "b")

# 3. CE QUI SE PASSE 17.6 – 30.5
s = newh(17.6, 30.6)
s.wipe(17.55)
sh(s, "v8-pm-colonne", 17.6, 18.9, 1.0, 1.14, top=260, height=980)
s.text("CE QUI SE PASSE", 17.7, 130, 100, "#fff", out=18.8)
sh(s, "v8-pm-hanche", 18.9, 21.4, 1.0, 1.14, top=260, height=980)
s.chip("tes hanches se raidissent", 19.9, 1260, "y")
sh(s, "v8-pm-fessiers", 21.4, 23.0, 1.0, 1.14, top=260, height=980)
s.chip("tes fessiers s'endorment", 21.7, 1260, "y")
sh(s, "v8-pm-lombaires", 23.0, 26.4, 1.0, 1.14, top=260, height=980)
s.chip("ton dos compense", 23.2, 1260, "r")
sh(s, "v8-gm-lombaires", 26.4, 28.2, 1.0, 1.12, top=250, height=980)
s.chip("le bas du dos souffre", 26.7, 1260, "r")
sh(s, "v8-gm-hanche", 28.2, 29.1, 1.0, 1.12, top=250, height=980)
sh(s, "v8-gm-fessiers", 29.1, 30.6, 1.0, 1.12, top=250, height=980)
s.chip("hanches et fessiers à réveiller", 28.3, 1260, "y", size=44)

# 4. LES 3 CHOSES 30.5 – 35.1
s = newh(30.5, 35.1)
s.text("3 CHOSES", 30.6, 130, 150, Y, out=34.9)
t_sol, t_min, t_cui = tw("sol,", 31.5), tw("minutes", 32.5), tw("cuillère")
sh(s, "v8-pm-serviette", t_sol - 0.05, t_min - 0.05, 1.0, 1.14, top=300, height=900)
s.chip("le sol", t_sol, 1260, "y")
sh(s, "v7-g-10", t_min - 0.05, t_cui - 0.05, 1.0, 1.1, top=420, height=700)
s.chip("dix minutes", t_min, 1260, "y")
sh(s, "v8-gm-cuillere", t_cui - 0.05, 35.15, 1.0, 1.1, top=240, height=1000)
s.chip("et une cuillère", t_cui, 1260, "y")
SFX.append(("pop", t_cui, -12))

# 5. UN : CHAT-VACHE 35.1 – 49.7
s = newh(35.1, 49.7)
sh(s, "v7-g-1", 35.1, 36.9, 1.0, 1.1, top=420, height=700)
s.text("LE CHAT-VACHE", 35.5, 130, 100, "#fff", out=36.9)
sh(s, "v8-ex-vache", 36.9, 40.7, 1.0, 1.2, fx=.5, top=330, height=900)
s.chip("à quatre pattes", 37.2, 1260, "")
sh(s, "v8-ge-chat", 40.7, 42.7, 1.0, 1.12, top=250, height=980)
s.chip("tu arrondis en soufflant", 40.9, 1260, "y")
sh(s, "v8-ge-vache", 42.7, 44.9, 1.0, 1.12, top=250, height=980)
s.chip("tu creuses en inspirant", 42.9, 1260, "b")
sh(s, "v7-g-10", 44.9, 46.8, 1.0, 1.1, top=420, height=700)
s.chip("10 fois, lentement", 45.1, 1260, "y")
sh(s, "v8-xn-soulage", 46.8, 49.8, 1.0, 1.1, top=250, height=1000)
s.chip("sans douleur", 47.0, 1260, "b")

# 6. DEUX : PONT FESSIER 49.7 – 64.7
s = newh(49.7, 64.8)
sh(s, "v7-g-2", 49.7, 51.8, 1.0, 1.1, top=420, height=700)
s.text("LE PONT FESSIER", 50.2, 130, 100, "#fff", out=51.7)
sh(s, "v8-ex-pont-debut", 51.8, 55.1, 1.0, 1.22, fx=.5, top=330, height=900)
s.chip("genoux pliés, pieds au sol", 52.0, 1260, "")
sh(s, "v8-ge-pont-haut", 55.1, 58.9, 1.0, 1.12, top=300, height=900)
s.chip("monte le bassin", 55.4, 1260, "y")
sh(s, "v8-gm-fessiers", 58.1, 58.9, 1.0, 1.12, top=250, height=980)
s.chip("serre les fessiers", 58.2, 1260, "b")
s.ring(58.9, 60.6, 2, left=790, top=170, size=230)
sh(s, "v8-ex-pont-haut", 58.9, 60.6, 1.0, 1.2, fx=.5, top=330, height=900)
s.text("3 × 10", 60.7, 130, 190, Y, out=62.5)
sh(s, "v8-ge-pont-debut", 60.6, 62.6, 1.0, 1.12, top=300, height=900)
s.text("= 40 ?", 62.7, 130, 190, Y, out=64.7)
sh(s, "v8-ex-pont-haut", 62.6, 64.8, 1.0, 1.2, fx=.5, top=330, height=900)
s.chip("40 répétitions en tout", 62.8, 1260, "y")

# 7. TROIS : LA HANCHE 64.7 – 78.2
s = newh(64.7, 78.3)
sh(s, "v7-g-3", 64.7, 66.6, 1.0, 1.1, top=420, height=700)
s.text("LA HANCHE", 65.5, 130, 110, "#fff", out=66.5)
sh(s, "v8-ge-fente", 66.6, 70.5, 1.0, 1.12, top=300, height=900)
s.chip("un genou sur une serviette", 67.1, 1260, "y")
sh(s, "v8-ex-fente", 70.5, 73.6, 1.0, 1.15, top=250, height=980)
s.arrow(70.9, 330, 700, 560, 700, out=73.5)
s.chip("tu avances le bassin", 70.8, 1260, "")
sh(s, "v8-gm-hanche", 73.6, 76.2, 1.0, 1.12, top=250, height=980)
s.chip("le devant de la hanche s'étire", 74.0, 1260, "b", size=44)
sh(s, "v8-ge-fente", 76.2, 78.3, 1.0, 1.1, top=300, height=900)
s.ring(76.3, 78.2, 30, left=790, top=170, size=230)
s.chip("30 s de chaque côté", 76.4, 1260, "y")

# 8. LA RÈGLE 78.2 – 93.7 (la vidéo vit dans sa propre scène : un balayage dans la même scène la masquait)
s = newh(78.2, 80.1)
card(s, 78.25, "LA RÈGLE", "SANS DOULEUR", hold=1.5)
s = newh(80.0, 88.1)
s.clip("c3", 80.0, 8.0, mstart=0.0)
s.chip("jamais de douleur vive", 80.1, 1260, "r")
s.chip("une gêne qui se relâche : oui", 81.7, 1260, "b", size=46)
s.chip("une douleur qui pique : non", 83.6, 1260, "r", size=46)
s.cross(84.4, left=700, top=300, size=240, out=87.8)
s = newh(88.0, 93.8)
s.raw('<svg class="ic" id="med" viewBox="0 0 100 100" style="left:340px;top:420px;width:400px;height:400px"><path d="M38 8 H62 V38 H92 V62 H62 V92 H38 V62 H8 V38 H38 Z" fill="#ED7417"/></svg>', "",
      'tl.fromTo("#med",{opacity:0,scale:.3,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.4)"},at(88.3));tl.to("#med",{opacity:0,duration:.12,ease:"none",immediateRender:false},at(93.5));')
s.text("TON MÉDECIN", 88.7, 900, 110, "#fff", out=93.5)
SFX.append(("pop", 88.3, -14))
s.chip("jambe qui s'engourdit · après une chute", 88.6, 1260, "r", size=40)

# 9. LE SECOND DEGRÉ + BOUGER 93.7 – 107.4
s = newh(93.7, 107.5)
s.wipe(93.6)
sh(s, "v8-mt-chaise", 93.7, 97.4, 1.0, 1.12, top=280, height=950)
s.chip("ne plus jamais t'asseoir", 94.0, 1260, "y")
sh(s, "c-shrug", 97.4, 98.7, 1.0, 1.08, top=330, height=900)
s.text("FACILE ?", 97.5, 130, 150, Y, out=98.6)
sh(s, "cd-walk", 98.7, 101.7, 1.0, 1.1, top=300, height=950)
s.chip("bouger régulièrement", 99.0, 1260, "b")
sh(s, "v8-mt-bureau", 101.7, 103.4, 1.0, 1.1, top=300, height=900)
s.chip("lève-toi toutes les demi-heures", 101.9, 1260, "y", size=44)
sh(s, "v8-mt-chrono", 103.4, 104.8, 1.0, 1.1, top=300, height=900)
s.chip("marche une minute", 103.6, 1260, "b")
sh(s, "c-think", 104.8, 107.5, 1.0, 1.1, top=330, height=900)
s.chip("mon secret", 105.0, 1260, "y")

# 10. CALIBODI 107.4 – 110.6
s = newh(107.4, 110.7)
s.wipe(107.3)
t_app = tw("l'application")
sh(s, "l-cali3", 107.6, 110.7, 0.9, 1.08, top=330, height=500)
s.raw('<img id="app-ic" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:380px;top:760px;width:320px;height:320px;border-radius:70px;opacity:0" />', "",
      f'tl.fromTo("#app-ic",{{opacity:0,scale:0,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(t_app - 0.1)}));')
SFX.append(("notification", t_app, -14))
s.chip("l'application CaliBodi", t_app + 0.2, 1260, "y")

# 11. LE RÉSULTAT 110.6 – 121.6
s = newh(110.6, 121.7)
s.wipe(110.5)
sh(s, "v8-co-chrono", 110.6, 112.2, 1.0, 1.1, top=250, height=980)
s.text("TON RÉSULTAT", 110.7, 130, 100, Y, out=112.1)
sh(s, "v8-co-pointe", 112.2, 114.5, 1.0, 1.1, top=250, height=980)
s.chip("tu te lèves sans grimacer ?", 112.5, 1260, "b", size=46)
sh(s, "v8-co-bravo", 114.5, 116.2, 1.0, 1.1, top=250, height=980)
s.text("PARFAIT", 114.6, 130, 130, Y, out=116.1)
SFX.append(("check", 114.6, -14))
sh(s, "v8-xq-dos-feu", 116.2, 117.4, 1.0, 1.1, top=250, height=980)
s.chip("encore mal ?", 116.3, 1260, "r")
sh(s, "o-calendar", 117.4, 121.7, 1.0, 1.12, top=300, height=800)
s.text("7 JOURS", 117.6, 130, 170, Y, out=121.5)
s.chip("la séance tous les jours", 118.2, 1260, "y")

# 12. APPEL À L'ACTION 121.6 – 130.3
s = newh(121.6, 130.4)
sh(s, "b-speech", 121.6, 124.0, 1.0, 1.1, top=260, height=950)
s.text("TON POINT DOULOUREUX", 121.8, 130, 72, Y, out=123.9)
s.chip("en commentaire", 122.4, 1260, "b")
t_as, t_pe, t_re = tw("assis,", 123.5), tw("penché"), tw("réveil")
sh(s, "cd-desk", 124.0, t_pe - 0.05, 1.0, 1.1, top=300, height=900)
s.chip("assis", t_as, 1260, "y")
sh(s, "v8-co-demo", t_pe - 0.05, t_re - 0.05, 1.0, 1.1, top=250, height=980)
s.chip("penché", t_pe, 1260, "y")
sh(s, "t-alarm", t_re - 0.05, 126.6, 1.0, 1.1, top=300, height=900)
s.chip("au réveil", t_re, 1260, "y")
sh(s, "e-fier", 126.6, 130.4, 1.0, 1.1, top=300, height=900) if False else None
sh(s, "v7-e-fier", 126.6, 130.4, 1.0, 1.1, top=250, height=980)
s.chip("ce que je n'ai pas expliqué…", 127.0, 1260, "y", size=44)

# 13. OUTRO
s = newh(130.2, D)
s.wipe(130.15)
s.raw('<img id="o-logo" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:400px;top:520px;width:280px;height:280px;border-radius:62px;opacity:0" />', "",
      f'tl.fromTo("#o-logo",{{opacity:0,scale:0,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(T["outro"] + 0.25)}));')
s.text("CaliBodi", T["outro"] + 0.55, 850, 150, "#fff", keep=True)
s.chip("calibodi.com", T["outro"] + 0.85, 1040, "y", size=84, keep=True)
SFX.append(("shimmer", T["outro"] + 0.2, -16))

