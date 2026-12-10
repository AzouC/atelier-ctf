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
| 04 | `ctf04-hidden-tree` | Exploration système Linux, fichiers cachés et encodage Base64 | `2222` (`ssh bob@localhost -p 2222`) | [@AzouC](https://github.com/AzouC) |
| 05 | `ctf05-stegano-lsb` | Stéganographie LSB (bits de poids faible dans une image PNG) | `8080` (`http://localhost:8080/paysage.png`) | [@AzouC](https://github.com/AzouC) |
| 06 | `ctf06-stored-xss` | Vol de cookie administrateur par faille XSS stockée | `5000` & `9000` (`http://localhost:5000`) | [@AzouC](https://github.com/AzouC) |

---

## Prérequis et déploiement

### Prérequis
- **Docker** et **Docker Compose** (`docker compose` ou `docker-compose`)
- **Outils clients** selon l'épreuve ciblée : navigateur web, `curl`, `ssh`, `netcat` (`nc`) / `telnet`, `git`, `python3` (avec `Pillow` pour le CTF 05)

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
- **CTF 04 (`ctf04-hidden-tree`) :** Conteneur Debian 12 exposant un serveur SSH (`bob` / `ctf_password`). Au démarrage, le script `build_tree.sh` génère une arborescence d'entreprise et dissimule le flag dans un dossier caché, un fichier caché et un encodage Base64.
- **CTF 05 (`ctf05-stegano-lsb`) :** Serveur HTTP statique construit via un `Dockerfile` multi-étapes (*multi-stage*) afin de ne livrer que l'image finale `paysage.png` sans exposer les scripts de génération. Le flag est encodé bit par bit dans les bits de poids faible (LSB) des canaux RGB. Un script de résolution est inclus :
  ```bash
  python3 solve.py paysage.png
  ```
- **CTF 06 (`ctf06-stored-xss`) :** Architecture à trois conteneurs isolés sur un réseau interne (`xss-web`, `xss-bot`, `xss-collector`). Le livre d'or Flask désactive l'échappement HTML via le filtre Jinja2 `| safe`, permettant d'injecter un script qui exfiltre le cookie `flag` du navigateur Chromium automatisé (`xss-bot`) vers le serveur de collecte (`http://localhost:9000/log`).

---

## Contributeurs

- **Malo** — [@AzouC](https://github.com/AzouC) (structure du dépôt, `ctf01-sqli-login`, `ctf03-git-secret`, `ctf04-hidden-tree`, `ctf05-stegano-lsb`, `ctf06-stored-xss`)
- **jojo** — [@german-fryingpan](https://github.com/german-fryingpan) (`ctf02`)

---

## Avertissement légal et cadre d'utilisation

Les applications, scripts et configurations contenus dans ce dépôt comportent **des vulnérabilités introduites volontairement** à des fins strictement pédagogiques et d'entraînement (cadre scolaire BTS CIEL / résolution de CTF).

1. **Usage restreint :** Ce code ne doit en aucun cas être réutilisé dans un environnement de production ni servir de base à un service réel.
2. **Isolation réseau obligatoire :** Déployez ces conteneurs uniquement en local (`localhost`) ou au sein d'un réseau de laboratoire isolé et maîtrisé. Ne les exposez jamais sur Internet ou sur un réseau public.
3. **Responsabilité et cadre légal :** Les techniques d'exploitation illustrées dans cet atelier ne doivent être pratiquées que sur des systèmes vous appartenant ou pour lesquels vous disposez d'une autorisation écrite explicite. Conformément aux articles **323-1 et suivants du Code pénal**, tout accès ou maintien frauduleux dans un système de traitement automatisé de données est passible de sanctions pénales. Les auteurs déclinent toute responsabilité en cas d'utilisation détournée ou illicite des ressources de ce dépôt.
