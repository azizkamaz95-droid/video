
T = {"outro": tw("retrouve-nous") - 0.25}
SFX = []
scenes = []
CHAPTERS = [28.2, 37.7, 46.8, 53.6, 63.9, 73.3, 92.3]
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


# 1. ACCROCHE : de maigrichon à musclé 0 – 3.0
s = newh(0.0, 3.1)
sh(s, "sk-front", 0.1, 1.2, 1.0, 1.06, top=230, height=1020)
sh(s, "lv2", 1.2, 1.8, 1.0, 1.06, top=230, height=1020)
sh(s, "lv4", 1.8, 2.4, 1.0, 1.06, top=230, height=1020)
sh(s, "lv6", 2.4, 3.1, 1.0, 1.06, top=230, height=1020)
s.text("30 JOURS", 0.5, 130, 190, Y, out=3.0)
s.chip("fais ça tout de suite", 0.3, 1260, "y")
SFX.append(("impact-montee", 2.6, -14))

# 2. L'AURA (clip transformation Flow) 3.0 – 7.1
s = newh(3.0, 7.2)
s.clip("bc5", 3.0, 4.2, mstart=2.2)
s.chip("plus musclé", 3.1, 1260, "y")
s.chip("plus beau gosse", 4.3, 1260, "b") if False else None
s.chip("à une condition : rester régulier", 4.6, 1260, "r", size=44)

# 3. DIX MINUTES, ZÉRO MATÉRIEL 7.1 – 13.6
s = newh(7.1, 13.7)
s.clip("bc1", 7.1, 6.5, mstart=0.0)
s.chip("on démarre fort", 7.3, 1260, "y")
s.chip("10 minutes · zéro matériel", 9.1, 1260, "b")
s.chip("pose ton téléphone", 11.3, 1260, "r")

# 4. SÉCURITÉ 13.6 – 17.8
s = newh(13.6, 17.9)
t_epa, t_poi = tw("l'épaule"), tw("poignet")
sh(s, "g-forearms", 13.6, t_epa + 0.2, 1.0, 1.14, top=260, height=950)
s.chip("poignet", tw("poignet"), 1260, "r")
sh(s, "r-delt", t_epa + 0.2, 15.2, 1.0, 1.14, top=250, height=980)
s.chip("épaule", t_epa + 0.3, 1260, "r")
s.raw('<svg class="ic" id="med" viewBox="0 0 100 100" style="left:340px;top:420px;width:400px;height:400px"><path d="M38 8 H62 V38 H92 V62 H62 V92 H38 V62 H8 V38 H38 Z" fill="#ED7417"/></svg>', "",
      'tl.fromTo("#med",{opacity:0,scale:.3,rotation:-40},{opacity:1,scale:1,rotation:0,duration:.4,ease:"back.out(2.4)"},at(15.9));tl.to("#med",{opacity:0,duration:.12,ease:"none",immediateRender:false},at(17.7));')
s.text("TON MÉDECIN", 16.1, 900, 110, "#fff", out=17.7)
SFX.append(("pop", 15.9, -14))

# 5. LE PRINCIPE 17.8 – 28.2
s = newh(17.8, 28.3)
sh(s, "v7-g-4", 17.8, 18.8, 1.0, 1.1, top=420, height=700)
s.text("MOUVEMENTS", 18.0, 130, 100, "#fff", out=18.7)
sh(s, "t-alarm", 18.8, 20.7, 1.0, 1.1, top=300, height=900)
s.ring(18.9, 20.6, 40, left=790, top=170, size=230)
s.chip("40 s d'effort", 19.0, 1260, "y")
sh(s, "v8-mt-chrono", 20.7, 22.5, 1.0, 1.1, top=300, height=900)
s.ring(20.8, 22.4, 20, left=790, top=170, size=230)
s.chip("20 s de repos", 20.9, 1260, "b")
sh(s, "v9-bt-calendrier", 22.6, 25.4, 1.0, 1.1, top=300, height=950)
s.text("4 TOURS × 3 MIN", 22.7, 130, 80, Y, out=25.3)
s.text("= 15 MIN ?", 24.0, 1100, 110, "#fff", out=25.4)
sh(s, "st-burst", 25.5, 28.3, 1.0, 1.14, top=210, height=1020)
s.chip("sans t'arrêter · prêt ?", 25.7, 1260, "y")

# 6. POMPES 28.2 – 37.7
s = newh(28.2, 30.0)
card(s, 28.2, "MOUVEMENT 1", "LES POMPES", hold=1.5)
s = newh(30.0, 35.3)
s.clip("bc1", 30.0, 5.2, mstart=0.4)
s.chip("mains sous les épaules", 30.3, 1260, "")
s.chip("poitrine près du sol", 32.6, 1260, "y")
s.chip("tu remontes fort", 34.0, 1260, "b")
s = newh(35.2, 37.8)
sh(s, "v9-bd-poitrine", 35.2, 35.7, 1.0, 1.1, top=250, height=980) if False else None
sh(s, "p-chair-up", 35.4, 37.8, 1.0, 1.12, top=250, height=950)
s.text("TROP DUR ?", 35.5, 130, 130, "#fff", out=36.3)
s.chip("tes mains sur une chaise", 36.4, 1260, "y")

# 7. SQUATS 37.7 – 46.8
s = newh(37.7, 39.7)
card(s, 37.7, "MOUVEMENT 2", "LES SQUATS", hold=1.6)
s = newh(39.6, 46.9)
s.clip("bc3", 39.6, 7.2, mstart=0.0)
s.chip("pieds largeur d'épaules", 39.8, 1260, "")
s.chip("talons au sol · dos droit", 42.2, 1260, "y")
s.chip("les genoux suivent les pieds", 45.1, 1260, "b", size=44)

# 8. PLANCHE 46.8 – 53.6
s = newh(46.8, 48.8)
card(s, 46.8, "MOUVEMENT 3", "LA PLANCHE", hold=1.7)
s = newh(48.7, 53.7)
s.clip("bc4", 48.7, 5.0, mstart=0.0)
s.chip("avant-bras au sol", 48.9, 1260, "")
s.chip("fesses et ventre serrés", 51.0, 1260, "y")
s.chip("tu respires", 52.6, 1260, "b")

# 9. MOUNTAIN CLIMBERS 53.6 – 63.9
s = newh(53.6, 56.0)
card(s, 53.6, "MOUVEMENT 4", "MOUNTAIN CLIMBERS", hold=1.9)
s = newh(55.9, 64.0)
s.clip("bc2", 55.9, 8.0, mstart=0.0)
s.chip("position de pompe", 56.2, 1260, "")
s.chip("un genou, puis l'autre", 57.6, 1260, "y")
s.text("VITE !", 59.3, 130, 190, Y, out=60.2)
s.chip("le plombier moustachu tout en rouge…", 60.6, 1260, "b", size=40)

# 10. LA ROUTINE 63.9 – 73.3
s = newh(63.9, 73.4)
s.wipe(63.8)
sh(s, "v9-bt-calendrier", 64.0, 69.4, 1.0, 1.12, top=300, height=950)
s.text("ROUTINE EXPRESS", 64.1, 130, 90, Y, out=65.3)
SFX.append(("check", 64.0, -14))
s.text("3 × PAR SEMAINE", 65.5, 130, 100, Y, out=69.3)
s.chip("30 jours · un jour de repos entre chaque", 66.0, 1260, "y", size=40)
sh(s, "v9-bt-tunnel", 69.4, 72.0, 1.0, 1.12, top=300, height=950)
s.chip("les progrès s'accélèrent", 69.8, 1260, "b")
sh(s, "v9-bt-chemin", 72.0, 73.4, 1.0, 1.12, top=300, height=950)
s.chip("jour après jour", 72.2, 1260, "y")

# 11. PETITE HISTOIRE 73.3 – 92.3
s = newh(73.3, 92.4)
s.wipe(73.2)
sh(s, "v9-bh-livre", 73.4, 77.3, 1.0, 1.12, top=300, height=950)
s.text("PETITE HISTOIRE", 73.5, 130, 90, Y, out=75.0)
s.chip("« Convict Conditioning » · Paul Wade · 2009", 75.2, 1260, "b", size=38)
sh(s, "v9-bh-cellule", 77.3, 82.2, 1.0, 1.12, top=300, height=950)
s.chip("des détenus, sans aucun matériel", 77.8, 1260, "y", size=44)
sh(s, "v9-bh-cour", 82.2, 85.4, 1.0, 1.12, top=300, height=950)
s.chip("des pompes et des squats, de plus en plus durs", 82.6, 1260, "", size=40)
sh(s, "v9-bh-stade", 85.4, 89.0, 1.0, 1.12, top=300, height=950)
s.chip("Herschel Walker · propos rapportés", 85.8, 1260, "b", size=42)
sh(s, "v9-bh-sprint", 89.0, 92.4, 1.0, 1.12, top=300, height=950)
s.chip("pompes · abdos · sprints", 89.3, 1260, "y")

# 12. CALIBODI 92.3 – 96.7
s = newh(92.3, 96.8)
s.wipe(92.2)
t_app = tw("l'application")
sh(s, "c-think", 92.4, 93.8, 1.0, 1.1, top=330, height=900)
s.chip("mon secret pour tenir", 92.6, 1260, "y")
s.wipe(93.7)
sh(s, "l-cali3", 93.9, 96.8, 0.9, 1.08, top=330, height=500)
s.raw('<img id="app-ic" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:380px;top:760px;width:320px;height:320px;border-radius:70px;opacity:0" />', "",
      f'tl.fromTo("#app-ic",{{opacity:0,scale:0,rotation:-25}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(t_app - 0.1)}));')
SFX.append(("notification", t_app, -14))
s.chip("l'application CaliBodi", t_app + 0.2, 1260, "y")

# 13. APPEL À L'ACTION 96.7 – 103.9
s = newh(96.7, 104.0)
sh(s, "v9-bh-calix", 96.7, 101.0, 1.0, 1.1, top=260, height=1000)
s.text("TESTE ET FILME", 96.9, 130, 100, Y, out=100.9)
s.chip("à quel tour tu as craqué ?", 98.0, 1260, "b")
ws = [tw("un,", 100.9), tw("deux,", 100.9), tw("trois", 100.9), tw("quatre?", 100.9)]
names = ["v7-g-1", "v7-g-2", "v7-g-3", "v7-g-4"]
for k in range(4):
    end = ws[k + 1] - 0.05 if k < 3 else 103.7
    sh(s, names[k], ws[k] - 0.05, end, 1.0, 1.1, top=420, height=700)

# 14. OUTRO
s = newh(103.8, D)
s.wipe(103.75)
s.raw('<img id="o-logo" src="assets/brand/icon-512.png" alt="CaliBodi" style="position:absolute;left:400px;top:520px;width:280px;height:280px;border-radius:62px;opacity:0" />', "",
      f'tl.fromTo("#o-logo",{{opacity:0,scale:0,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.4)"}},at({r(T["outro"] + 0.25)}));')
s.text("CaliBodi", T["outro"] + 0.55, 850, 150, "#fff", keep=True)
s.chip("calibodi.com", T["outro"] + 0.85, 1040, "y", size=84, keep=True)
SFX.append(("shimmer", T["outro"] + 0.2, -16))

