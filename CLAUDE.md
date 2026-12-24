# Projet vidéos CaliBodi (Calix)

**Avant toute création de script, de vidéo, de miniature, de description ou de publication, lire et suivre à la lettre `shorts/PLAYBOOK.md`.**

Points à ne jamais oublier (détail dans le PLAYBOOK) :
- **Quand l'utilisateur dit « publie » (go publie, OK publie, publie partout…), publier TOUT DE SUITE sur tous les réseaux, sans planifier et sans proposer de date** (règle du 2026-12-08, répétée 4 fois). Ne planifier à une heure du PLANNING que s'il le demande explicitement (« planifie », « selon le planning »).
- Rien n'est publié sans accord explicite de l'utilisateur (script, puis vidéo, puis heure). Publication planifiée via `queue/` du dépôt `azizkamaz95-droid/calibodi-publish`.
- Motion design, schémas et chiffres animés AUTORISÉS (règle du 2026-12-18, voir PLAYBOOK) ; aucune femme à l'image, aucun logo ; visages d'hommes : NE PLUS LES FLOUTER (règle du 2026-12-11, demandée par l'utilisateur : « ne refloute pas les visages ») ; jamais de chiffre inventé (sources affichées à l'écran).
- **Générique : ajouter `shorts/intro/calix-intro.mp4` devant TOUTES les vidéos** via `shorts/lib/add_intro.sh` (règle du 2026-12-24 ; variante `--teaser 3` à tester ; voir PLAYBOOK).
- Phrases simples, un seul sujet par vidéo, structure « 3 faits, le dernier va te surprendre », fin avec CaliBodi / calibodi.com.
- Une vidéo par jour, sujets variés ; ne pas refaire ni relire d'anciennes vidéos (crédits limités).
- Images choisies selon le SUJET exact (boissons énergisantes = canettes ; énergie/effort = musculation, jamais d'escaliers ni de café hors sujet) ; apostrophes toujours lues correctement ; musique « the-plan » retirée (voir `shorts/PLAYBOOK.md` §12).
- Écrire CaliBodi exactement ainsi. Ne jamais écrire de clé ou mot de passe dans un fichier.
- Images : jamais les mêmes clips d'un jour à l'autre, de haute qualité, et qui montrent exactement le mouvement dit dans l'audio (étirements = étirements, pas un développé couché) ; voir `shorts/PLAYBOOK.md` §12 règle 4.
- Images : toujours le thème exact du sujet sur TOUTE la vidéo (abdos = abdos d'hommes en vidéo ou en photo ; poids = balance/mètre ; dîner = un dîner), jamais d'images d'ambiance pour remplir ; voir `shorts/PLAYBOOK.md` §12 règle 5.
- Voix : jamais de collage d'élision non écouté ; avant la voix `shorts/lib/elision_select.py`, après la voix `shorts/lib/voice_audit.py` (réécoute automatique de toute la voix, aucune lettre lue seule : « N, était ») et donner à l'utilisateur la liste « à écouter » ; relecture orthographique de tous les textes affichés (voir `shorts/PLAYBOOK.md` §Contrôle objectif des mots à risque).
