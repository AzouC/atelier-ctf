#!/bin/sh
set -e

WORK_DIR="/tmp/work-repo"
TARGET_REPO="${REPO_BASE}/intranet-cogip.git"

rm -rf "$WORK_DIR" "$TARGET_REPO"
mkdir -p "$WORK_DIR" "$REPO_BASE"

cd "$WORK_DIR"
git init -b main
git config user.name "Jean Dupont"
git config user.email "j.dupont@cogip.local"

# Commit 1 : Initialisation du projet
cat << 'PY' > app.py
import os

def demarrer():
    print("Démarrage de l'intranet Cogip...")

if __name__ == "__main__":
    demarrer()
PY
echo "# Intranet Cogip" > README.md
git add .
git commit -m "Initialisation du projet intranet"

# Commit 2 : Erreur du développeur (secret commité en clair)
cat << PY > config.py
# Configuration de production
API_SECRET = "${FLAG}"
DB_HOST = "db.cogip.local"
PY
git add config.py
git commit -m "Ajout du fichier de configuration"

# Commit 3 : Tentative de correction (suppression du secret)
cat << 'PY' > config.py
import os

# Configuration de production
API_SECRET = os.environ.get("API_SECRET", "")
DB_HOST = "db.cogip.local"
PY
git add config.py
git commit -m "Correctif sécurité : retrait de la clé en dur"

# Commit 4 : Activité normale ultérieure
echo "Version 1.1 - En production" >> README.md
git add README.md
git commit -m "Mise à jour de la documentation"

# Conversion en dépôt nu (bare) pour git daemon
git clone --bare "$WORK_DIR" "$TARGET_REPO"
rm -rf "$WORK_DIR"
