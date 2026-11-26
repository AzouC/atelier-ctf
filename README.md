# Atelier CTF

Épreuves de cybersécurité de type Capture The Flag, conçues et conteneurisées
avec Docker Compose. Format des flags : `CIEL{...}`.

## Prérequis

- Docker et Docker Compose

## Lancement

    cd ctfXX-nom
    docker compose up --build

## Épreuves

| N°  | Dossier             | Thème                          | Port  |
|-----|---------------------|--------------------------------|-------|
| 01  | ctf01-sqli-login    | Injection SQL (contournement d'authentification) | 5000 |

## Avertissement

Ces applications sont volontairement vulnérables. Ne les exposez pas
sur un réseau non maîtrisé.
