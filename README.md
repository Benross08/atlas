# Atlas des styles web

Site statique servi sur https://atlas.benross.ch (fichier `/var/www/atlas/index.html`).

- `src/atlas.html` : la source à modifier (format artifact claude.ai).
- `build.py` : construit `dist/index.html`, la page autonome.
- `deploy.sh` : construit et publie. La version remplacée reste dans `/var/www/atlas/index.prev.html`.

Après une modification, republier aussi l'artifact claude.ai.
