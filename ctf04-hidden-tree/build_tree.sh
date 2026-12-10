#!/bin/bash

BASE="${BASE:-/home/bob/Documents}"
FLAG="${FLAG:-CIEL{find_et_grep_sont_vos_amis}}"

# Création des dossiers de l'arborescence "normale"
mkdir -p "$BASE/Comptabilite/2025" \
         "$BASE/Comptabilite/2026" \
         "$BASE/Ressources_Humaines/Contrats" \
         "$BASE/Ressources_Humaines/Conges" \
         "$BASE/Informatique/Procedures" \
         "$BASE/Informatique/Logs_Serveurs" \
         "$BASE/Projets/Migration_Cloud" \
         "$BASE/Archives/2024" \
         "$BASE/Archives/2025/.sauvegardes_sys"

# Fichier d'indice à la racine du répertoire personnel (/home/bob/LISEZMOI.txt)
cat > "$(dirname "$BASE")/LISEZMOI.txt" <<EOT
Bienvenue sur le serveur de la Cogip.
Un administrateur a oublié un secret quelque part dans le dossier Documents.
Retrouvez-le, il a la forme CIEL{...}
EOT

# Génération de fichiers "bruit" crédibles
cat > "$BASE/Comptabilite/2026/bilan_q1.txt" <<EOT
Bilan trimestriel Cogip - Q1 2026
Chiffre d'affaires : 412 500 EUR
Statut : Validé par la direction.
EOT

cat > "$BASE/Ressources_Humaines/Conges/planning_ete.csv" <<EOT
Employe;Service;Debut;Fin
Alice;Compta;2026-07-10;2026-07-24
Bob;IT;2026-08-01;2026-08-15
EOT

cat > "$BASE/Informatique/Procedures/acces_ssh.md" <<EOT
# Procédure d'accès interne
Les sauvegardes critiques ne doivent jamais être stockées en clair sur le partage utilisateur.
Penser à purger les anciens répertoires cachés dans Archives.
EOT

for i in $(seq 1 15); do
    echo "[2026-11-$i 08:00:01] INFO: Sauvegarde quotidienne OK - 0 erreur" > "$BASE/Informatique/Logs_Serveurs/backup_node_$i.log"
done

cat > "$BASE/Projets/Migration_Cloud/notes_reunion.txt" <<EOT
Point hebdomadaire :
- Migration des bases MariaDB terminée.
- Audit des permissions fichiers prévu semaine prochaine.
EOT

# Dissimulation du flag : dossier caché + fichier caché + contenu encodé en Base64
CONTENU_SECRET="Note confidentielle admin - Clef de validation : $FLAG"
printf "%s" "$CONTENU_SECRET" | base64 > "$BASE/Archives/2025/.sauvegardes_sys/.note_admin.b64"
