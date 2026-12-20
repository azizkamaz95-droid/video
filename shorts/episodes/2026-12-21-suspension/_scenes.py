
T = {"outro": tw("retrouve-nous") - 0.25}
SFX = []
scenes = []
CHAPTERS = [25.2, 34.6, 42.1, 54.0, 75.2, 94.0]
V = lambda n: n if re.match(r"v\d-", n) else "v5-" + n


def newh(t0, t1):
    s = Scene(f"s{len(scenes) + 1}", t0, t1, mapped=False)
    scenes.append(s)
    return s


def sh(s, name, a, b, z0=1.0, z1=1.14, **kw):
    kw.setdefault("top", 240)
    kw.setdefault("height", 1000)
    return s.shot(V(name), a, b, z0, z1, **kw)


def card(s, t0, kicker, title, hold=1.5, top=700):
    s.wipe(t0 - 0.05)
    s.text(kicker, t0 + 0.2, top, 46, "#fff", out=t0 + hold)
    s.text(title, t0 + 0.3, top + 90, 112 if len(title) < 14 else 88, Y, out=t0 + hold)
    SFX.append(("stamp", t0 + 0.25, -14))


# 1. ACCROCHE 0 – 9.3
s = newh(0.0, 9.3)
sh(s, "cg-pullup", 0.0, 1.9, 1.0, 1.15, fx=.5, fy=.4, top=330, height=920)
s.text("UNE TRACTION ?", 0.15, 130, 100, "#fff", out=1.8)
sh(s, "v6-hg-front", 1.9, 5.6, 1.0, 1.12, top=330, height=920)
s.chip("jamais appris à pendre", 3.0, 1260, "y")
s.text("PENDRE", 4.0, 130, 190, Y, out=5.5)
sh(s, "v7-g-attends", 4.0, 5.6, 0.9, 1.05, top=520, height=500) if False else None
sh(s, "fx-shock", 5.6, 7.3, 1.0, 1.12, top=240, height=1000)
s.text("2 MIN", 5.8, 130, 190, Y, out=7.2)
sh(s, "v6-hr-lats", 7.3, 9.3, 1.0, 1.12, top=250, height=980)
s.chip("tu vas être choqué", 7.5, 1260, "r")
SFX.append(("battement-lent", 7.3, -16, 2.0))

# 2. DÉFINITION 9.3 – 20.6
s = newh(9.3, 20.6)
s.wipe(9.2)
sh(s, "v6-hg-front", 9.4, 11.3, 1.0, 1.12, top=230, height=1020)
s.chip("pendre, c'est juste ça", 9.7, 1260, "")
sh(s, "v6-hc-hands", 11.3, 13.2, 1.0, 1.12, top=250, height=980)
s.chip("tes deux mains sur la barre", 11.5, 1260, "y")
sh(s, "v6-hg-side", 13.2, 15.5, 1.0, 1.12, top=230, height=1020)
s.chip("pieds décollés", 13.7, 1260, "b")
sh(s, "c-shrug", 15.5, 18.7, 1.0, 1.08, top=330, height=900)
s.chip("tellement facile ?", 16.0, 1260, "y")
sh(s, "v7-g-attends", 18.7, 20.6, 0.95, 1.1, top=520, height=500)
s.chip("essaie", 19.0, 1260, "b")

# 3. LES 3 CHOSES 20.6 – 25.2
s = newh(20.6, 25.2)
s.text("3 CHOSES", 20.7, 130, 150, Y, out=22.0)
sh(s, "e-doorbar", 21.0, 23.3, 1.0, 1.14, top=300, height=900)
s.chip("une barre", 22.2, 1260, "y")
sh(s, "v6-hc-hands", 23.3, tw("fourchette") - 0.05, 1.0, 1.1, top=250, height=980)
s.chip("tes deux mains", 23.35, 1260, "y")
t_f = tw("fourchette")
sh(s, "v7-o-fork", t_f - 0.05, 25.2, 1.0, 1.15, top=320, height=800)
s.chip("et une fourchette", t_f, 1260, "y")
SFX.append(("pop", t_f, -12))

# 4. UN : LA PRISE 25.2 – 34.6
s = newh(25.2, 34.6)
sh(s, "v7-g-1", 25.2, 26.9, 1.0, 1.12, top=420, height=700)
s.text("TA PRISE", 25.9, 130, 120, "#fff", out=26.8)
sh(s, "v6-hr-forearms", 26.9, 28.9, 1.0, 1.12, top=250, height=980)
s.chip("tes avant-bras brûlent", 27.1, 1260, "y")
sh(s, "v6-hc-onehand", 28.9, 31.6, 1.0, 1.12, top=250, height=980)
s.chip("c'est ta main qui lâche en premier", 29.3, 1260, "r", size=44)
sh(s, "v6-hc-forearms", 31.6, 34.6, 1.0, 1.12, top=250, height=980)
s.chip("plus ta prise tient, plus tu progresses", 31.9, 1260, "b", size=40)

# 5. DEUX : LES ÉPAULES 34.6 – 42.1
s = newh(34.6, 42.1)
sh(s, "v7-g-2", 34.6, 36.4, 1.0, 1.12, top=420, height=700)
s.text("TES ÉPAULES", 35.2, 130, 110, "#fff", out=36.3)
sh(s, "v6-hc-back", 36.4, 39.6, 1.0, 1.12, top=250, height=980)
s.chip("ton poids les étire doucement", 36.8, 1260, "y", size=46)
sh(s, "v6-hr-delt", 39.6, 42.2, 1.0, 1.12, top=250, height=980)
s.chip("les coachs s'en servent", 39.8, 1260, "b")

# 6. TROIS : LE VENTRE (montée de tension, SANS silence) 42.1 – 54.0
s = newh(42.1, 54.0)
SFX.append(("tension-cine", 41.8, -6, 8.0))
SFX.append(("battement-lent", 42.4, -10, 5.5))
sh(s, "v7-g-3", 42.1, 43.0, 1.0, 1.12, top=420, height=700)
sh(s, "v7-y-double", 43.0, 45.28, 1.0, 1.55, fx=.45, fy=.45, top=250, height=1000)
s.chip("celle-là, personne ne s'y attend", 43.2, 1260, "y", size=44)
sh(s, "v6-hr-abs", 45.28, 46.9, 1.0, 1.12, top=250, height=980)
s.text("TON VENTRE", 45.4, 130, 130, Y, out=46.8)
sh(s, "v6-hg-swing", 46.9, 49.5, 1.0, 1.12, top=230, height=1020)
s.chip("pour ne pas te balancer…", 47.1, 1260, "")
sh(s, "v6-hc-abs", 49.5, 50.6, 1.0, 1.12, top=250, height=980)
s.chip("tes abdos se serrent", 49.6, 1260, "y")
sh(s, "v6-hr-upper", 50.6, 51.9, 1.0, 1.12, top=250, height=980)
s.chip("ton dos aussi", 50.8, 1260, "b")
sh(s, "v7-h-pose", 51.9, 54.1, 1.0, 1.12, top=210, height=1020)
s.chip("ton corps entier travaille", 52.1, 1260, "y")
SFX.append(("impact-montee", 51.9, -12))

# 7. LA RÈGLE + SÉCURITÉ 54.0 – 69.3
s = newh(54.0, 69.3)
card(s, 54.05, "LA RÈGLE", "BIEN PENDRE", hold=1.4)
sh(s, "v6-hg-back", 55.6, 58.0, 1.0, 1.12, top=230, height=1020)
s.chip("épaules basses", 55.8, 1260, "y")
sh(s, "v6-hg-shrug", 58.0, 58.5, 1.0, 1.08, top=230, height=1020)
s.cross(58.0, left=700, top=300, size=240, out=58.4)
sh(s, "v6-hg-swing", 58.4, 59.6, 1.0, 1.12, top=230, height=1020)
s.chip("pas de balancement", 58.5, 1260, "r")
s.cross(58.6, left=700, top=300, size=240, out=59.5)
sh(s, "fx-sweat", 59.6, 61.3, 1.0, 1.1, top=250, height=1000)
s.chip("respire normalement", 59.8, 1260, "b")
sh(s, "v6-hr-delt", 61.3, 63.0, 1.0, 1.1, top=250, height=980)
s.chip("épaule ou coude qui fait mal ?", 61.5, 1260, "r", size=44)
s.raw('<svg class="ic" id="med" viewBox="0 0 100 100" style="left:340px;top:420px;width:400px;height:400px"><path d="M38 8 H62 V38 H92 V62 H62 V92 H38 V62 H8 V38 H38 Z" fill="#ED7417"/></svg>', "",
      'tl.fromTo("#med",{opacity:0,scale:.3,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.4)"},at(63.0));tl.to("#med",{opacity:0,duration:.12,ease:"none",immediateRender:false},at(64.6));')
s.text("TON MÉDECIN", 63.3, 900, 110, "#fff", out=64.6)
SFX.append(("pop", 63.0, -14))
sh(s, "v6-hs-check", 64.7, 66.8, 1.0, 1.1, top=230, height=1020)
s.chip("barre bien fixée", 64.9, 1260, "y")
sh(s, "v6-hs-step", 66.8, 69.3, 1.0, 1.1, top=230, height=1020)
s.chip("trop haut ? monte sur une chaise", 67.1, 1260, "b", size=44)

# 8. BOXEUR 69.3 – 75.2
s = newh(69.3, 75.2)
sh(s, "v7-o-gloves", 69.3, 71.0, 1.0, 1.14, top=300, height=900)
s.chip("pas besoin de salle", 69.6, 1260, "y")
sh(s, "v7-o-bag", 71.0, 73.0, 1.0, 1.14, top=280, height=950)
s.chip("un boxeur de Philadelphie…", 71.2, 1260, "b")
sh(s, "v6-hg-front", 73.0, 75.3, 1.0, 1.12, top=230, height=1020)
s.chip("l'entraînement simple marche", 73.3, 1260, "y", size=46)

# 9. RÉGULARITÉ + CALIBODI 75.2 – 85.2
s = newh(75.2, 85.2)
s.wipe(75.1)
sh(s, "o-calendar", 75.3, 78.6, 1.0, 1.14, top=300, height=800)
s.text("UNE SEULE CHOSE", 75.4, 130, 100, "#fff", out=78.5)
sh(s, "v7-w-discipline", 78.6, 80.1, 0.95, 1.1, top=450, height=500) if False else None
sh(s, "w-discipline", 78.6, 80.1, 0.95, 1.1, top=450, height=500)
s.text("LA RÉGULARITÉ", 78.7, 1050, 100, Y, out=80.0)
sh(s, "c-think", 80.1, 82.1, 1.0, 1.1, top=330, height=900)
s.chip("mon secret", 80.4, 1260, "y")
t_app = tw("l'application")
s.wipe(82.0)
sh(s, "l-cali3", 82.2, 85.3, 0.9, 1.08, top=330, height=500)
s.raw('<img id="app-ic" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:380px;top:760px;width:320px;height:320px;border-radius:70px;opacity:0" />', "",
      f'tl.fromTo("#app-ic",{{opacity:0,scale:0,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(t_app - 0.1)}));')
SFX.append(("notification", t_app, -14))
s.chip("l'application CaliBodi", t_app + 0.2, 1260, "y")

# 10. LE PLAN 85.2 – 94.0
s = newh(85.2, 94.0)
sh(s, "o-calendar", 85.2, 86.0, 1.0, 1.1, top=300, height=800)
s.text("3 SÉANCES", 85.3, 130, 120, Y, out=86.0)
sh(s, "v6-hg-front", 86.0, 90.7, 1.0, 1.12, top=340, height=900)
s.ring(86.3, 88.5, 30, left=790, top=170, size=230)
s.chip("3 × 30 secondes", 88.0, 1260, "")
s.text("= 2 MIN", 89.0, 130, 150, Y, out=90.6)
sh(s, "g-fatigue", 90.7, 91.3, 1.0, 1.1, top=520, height=500) if False else None
sh(s, "v6-hr-biceps", 91.3, 94.0, 1.0, 1.12, top=340, height=900)
s.text("+5 s", 91.4, 130, 220, Y, out=93.9)
s.chip("chaque semaine", 91.8, 1260, "y")

# 11. BARÈME 94.0 – 106.6
s = newh(94.0, 106.8)
s.wipe(93.9)
s.text("TON TEMPS", 94.1, 130, 120, "#fff", out=95.2)
sh(s, "v6-hs-easy", 95.3, 99.5, 1.0, 1.1, top=340, height=900)
s.text("< 10 S", 95.4, 130, 190, Y, out=99.4)
s.chip("pieds au sol, une jambe aide", 96.5, 1260, "y", size=46)
sh(s, "v6-hg-side", 99.5, 102.0, 1.0, 1.1, top=340, height=900)
s.text("10 – 30 S", 99.6, 130, 170, Y, out=101.9)
s.chip("dans la moyenne", 100.3, 1260, "b")
sh(s, "v6-hg-knees", 102.0, 104.7, 1.0, 1.1, top=340, height=900)
s.text("> 30 S", 102.1, 130, 190, Y, out=104.6)
s.chip("+ genoux relevés", 102.8, 1260, "y")
sh(s, "v7-h-pose", 104.7, 106.9, 1.0, 1.12, top=340, height=900)
s.text("> 1 MIN", 104.8, 130, 190, Y, out=106.8)
s.chip("déjà costaud", 105.4, 1260, "b")
SFX.append(("check", 104.8, -14))

# 12. APPEL À L'ACTION 107.2 – 116.2
s = newh(106.8, 116.2)
sh(s, "g-stop", 106.8, 107.2, 1.0, 1.1, top=520, height=500) if False else None
sh(s, "o-notepad", 107.2, 109.6, 1.0, 1.14, top=280, height=900)
s.text("CHRONOMÈTRE-TOI", 107.3, 130, 84, Y, out=109.5)
sh(s, "b-speech", 109.6, 112.2, 1.0, 1.1, top=260, height=950)
s.text("TON TEMPS", 109.9, 130, 110, "#fff", out=112.1)
s.chip("en commentaire", 110.1, 1260, "b")
sh(s, "o-calendar", 112.2, 112.7, 1.0, 1.1, top=300, height=800)
s.text("DANS 4 SEMAINES", 110.2, 130, 80, "#fff", out=112.1) if False else None
sh(s, "v7-y-sourire", 112.7, 115.6, 1.0, 1.1, top=250, height=1000)
s.chip("ce que je n'ai pas expliqué", 113.0, 1260, "y", size=44)
sh(s, "v7-o-fork", 115.0, 116.3, 1.0, 1.2, top=320, height=800)
SFX.append(("pop", 115.0, -12))

# 13. OUTRO
s = newh(116.1, D)
s.wipe(116.05)
s.raw('<img id="o-logo" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:400px;top:520px;width:280px;height:280px;border-radius:62px;opacity:0" />', "",
      f'tl.fromTo("#o-logo",{{opacity:0,scale:0,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(T["outro"] + 0.25)}));')
s.text("CaliBodi", T["outro"] + 0.55, 850, 150, "#fff", keep=True)
s.chip("calibodi.com", T["outro"] + 0.85, 1040, "y", size=84, keep=True)
SFX.append(("shimmer", T["outro"] + 0.2, -16))

