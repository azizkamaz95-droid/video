# Générique CaliBodi (intro commune à toutes les vidéos)

Validé par l'utilisateur le 2026-12-24 (v7) : pages de BD qui se tournent de plus en plus vite, logo CALIBODI argenté sur fond rouge, son « impact-montee » calé sur le logo. 8 s.

- Fichier : `shorts/intro/calix-intro.mp4` (1080x1920, 30 i/s, son inclus).
- Source (rendu à refaire si besoin) : `shorts/episodes/2026-12-27-generique/` (`_scenes.py`, `make_pages2.py`, `build_gen_new.py` = `_base_head.py + _scenes.py + _base_tail.py`).
- Ajout devant une vidéo : `shorts/lib/add_intro.sh <video.mp4> <sortie.mp4> [--teaser SECONDES] [--continue]`.
  - sans option : générique, puis la vidéo.
  - `--teaser 3` : les 3 premières secondes de la vidéo (l'accroche), puis le générique, puis la vidéo en entier.
  - `--teaser 3 --continue` : accroche, générique, puis la suite de la vidéo à partir de la 3e seconde (à n'utiliser que si la coupe tombe entre deux phrases).
- Ordre de fabrication : montage → `master_loud.sh`/`master_voice.sh` → **`add_intro.sh`** → `add_cover.sh` (la miniature reste la toute première image).
