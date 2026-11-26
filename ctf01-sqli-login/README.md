# CTF 01 : Maria, la clef !

Intranet de la Cogip avec un formulaire d'authentification.
Objectif : se connecter en tant qu'administrateur sans connaître son mot de passe.

## Lancement

    docker compose up --build

Accès : http://localhost:5000

## Architecture

- `db` : MariaDB 11, initialisée par `db/init.sql`
- `web` : application Flask vulnérable

## Réinitialisation

    docker compose down -v
