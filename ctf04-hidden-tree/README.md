# CTF 04 : Caché dans l'arborescence

## Objectif
Se connecter en SSH sur le serveur de fichiers de la Cogip et retrouver un secret dissimulé dans l'arborescence (dossier caché, fichier caché et encodage Base64).

## Lancement
```bash
docker compose up -d --build
```

## Connexion
```bash
ssh bob@localhost -p 2222
```
Mot de passe : `ctf_password`

## Résolution
```bash
cat ~/LISEZMOI.txt
find ~/Documents -name ".*" -ls
cat ~/Documents/Archives/2025/.sauvegardes_sys/.note_admin.b64 | base64 -d
```
