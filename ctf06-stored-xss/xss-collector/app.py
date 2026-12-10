from datetime import datetime
import html
from flask import Flask, request

app = Flask(__name__)
journal = []  # en mémoire uniquement


@app.route("/log")
def afficher_journal():
    if not journal:
        return "<h1>Journal du collecteur</h1><p>Aucune requête reçue pour le moment.</p>"

    lignes = "".join(f"<li><code>{html.escape(entree)}</code></li>" for entree in journal)
    return f"<h1>Journal du collecteur</h1><ul>{lignes}</ul>"


@app.route("/", defaults={"chemin": ""})
@app.route("/<path:chemin>")
def collecter(chemin):
    horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    url_complete = request.full_path.rstrip("?")
    entree = f"[{horodatage}] {request.remote_addr} -> {url_complete}"
    journal.append(entree)
    del journal[:-100]
    return "ok", 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
