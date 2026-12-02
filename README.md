# Atelier CTF — Conception d'épreuves de cybersécurité

Dépôt regroupant des épreuves de type **Capture The Flag (CTF)** conçues, vulnérabilisées volontairement et conteneurisées avec **Docker** et **Docker Compose** dans le cadre du **BTS CIEL** (option Informatique et Réseaux).

- **Objectif pédagogique :** Comprendre le fonctionnement interne d'une faille ou d'un mécanisme réseau en construisant l'environnement vulnérable plutôt qu'en se limitant à son exploitation.
- **Format des flags :** `CIEL{texte_en_minuscules_sans_espaces}`
- **Isolation :** Chaque dossier est autonome et déploie sa propre infrastructure sur un réseau Docker dédié (`bridge`).

---

## Épreuves disponibles

| N° | Dossier | Thème & mécanisme | Port / Accès | Auteur |
|----|---------|-------------------|--------------|--------|
| 01 | `ctf01-sqli-login` | Injection SQL (contournement d'authentification) | `5000` (`http://localhost:5000`) | [@AzouC](https://github.com/AzouC) |
| 02 | `ctf02` | Scripting réseau TCP (timeout strict de 2 s sur 10 questions) | `4000` (`nc localhost 4000`) | [@german-fryingpan](https://github.com/german-fryingpan) |
| 03 | `ctf03-git-secret` | Fuite de secret dans l'historique Git (`git daemon`) | `9418` (`git://localhost:9418/intranet-cogip.git`) | [@AzouC](https://github.com/AzouC) |

---

## Prérequis et déploiement

### Prérequis
- **Docker** et **Docker Compose** (`docker compose` ou `docker-compose`)
- **Outils clients** selon l'épreuve ciblée : navigateur web, `netcat` (`nc`) / `telnet`, `git`, `python3`

### Lancement d'une épreuve
1. Se placer dans le répertoire de l'épreuve et démarrer les conteneurs en arrière-plan :
   ```bash
   cd ctfXX-nom
   docker compose up --build -d
   ```
2. Une fois le flag validé, arrêter et supprimer les conteneurs et réseaux associés :
   ```bash
   docker compose down
   ```

---

## Détails techniques par épreuve

- **CTF 01 (`ctf01-sqli-login`) :** Application web Flask reliée à une base MariaDB. La requête de vérification des identifiants est assemblée par concaténation de chaînes sans requête préparée, permettant un contournement d'authentification sur le compte administrateur.
- **CTF 02 (`ctf02`) :** Serveur TCP multi-threadé en Python imposant un délai maximal de 2 secondes par réponse sur une série de 10 opérations arithmétiques ou inversions de chaînes. Un client automatisé de validation est fourni :
  ```bash
  python3 solve.py [hote] [port]
  ```
- **CTF 03 (`ctf03-git-secret`) :** Dépôt Git nu (*bare repository*) exposé en lecture seule sur le port `9418`. Une clé d'API a été commitée par erreur puis supprimée dans un commit ultérieur ; l'inspection de l'historique (`git log -p`) permet de la retrouver.

---

## Contributeurs

- **Malo** — [@AzouC](https://github.com/AzouC) (structure du dépôt, `ctf01-sqli-login`, `ctf03-git-secret`)
- **jojo** — [@german-fryingpan](https://github.com/german-fryingpan) (`ctf02`)

---

## Avertissement légal et cadre d'utilisation

Les applications, scripts et configurations contenus dans ce dépôt comportent **des vulnérabilités introduites volontairement** à des fins strictement pédagogiques et d'entraînement (cadre scolaire BTS CIEL / résolution de CTF).

1. **Usage restreint :** Ce code ne doit en aucun cas être réutilisé dans un environnement de production ni servir de base à un service réel.
2. **Isolation réseau obligatoire :** Déployez ces conteneurs uniquement en local (`localhost`) ou au sein d'un réseau de laboratoire isolé et maîtrisé. Ne les exposez jamais sur Internet ou sur un réseau public.
3. **Responsabilité et cadre légal :** Les techniques d'exploitation illustrées dans cet atelier ne doivent être pratiquées que sur des systèmes vous appartenant ou pour lesquels vous disposez d'une autorisation écrite explicite. Conformément aux articles **323-1 et suivants du Code pénal**, tout accès ou maintien frauduleux dans un système de traitement automatisé de données est passible de sanctions pénales. Les auteurs déclinent toute responsabilité en cas d'utilisation détournée ou illicite des ressources de ce dépôt.
