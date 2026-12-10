# CTF 05 : Stéganographie LSB

## Objectif
Télécharger l'image PNG exposée par le serveur HTTP et extraire le flag dissimulé dans les bits de poids faible (Least Significant Bit) des composantes RGB.

## Lancement

    docker-compose up -d --build

## Récupération et résolution

    curl -sO http://localhost:8080/paysage.png
    python3 solve.py paysage.png
