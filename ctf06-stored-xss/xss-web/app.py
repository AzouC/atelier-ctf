from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)
messages = []  # stockés en mémoire : remis à zéro à chaque redémarrage
MAX_MESSAGES = 20

PAGE = """
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Livre d'or Cogip</title></head>
<body>
  <h1>Livre d'or Cogip</h1>
  <form method="post" action="/poster">
    <input name="auteur" placeholder="Votre nom" required>
    <br>
    <textarea name="texte" placeholder="Votre message" required></textarea>
    <br>
    <button type="submit">Publier</button>
  </form>
  <h2>Messages</h2>
  {% for m in messages %}
    <div><strong>{{ m.auteur }}</strong> : {{ m.texte | safe }}</div>
  {% else %}
    <p>Aucun message pour le moment.</p>
  {% endfor %}
</body>
</html>
"""


@app.route("/")
def accueil():
    return render_template_string(PAGE, messages=messages)


@app.route("/poster", methods=["POST"])
def poster():
    auteur = request.form.get("auteur", "")[:50]
    texte = request.form.get("texte", "")[:500]
    messages.append({"auteur": auteur, "texte": texte})
    del messages[:-MAX_MESSAGES]
    return redirect("/")


@app.route("/ping")
def ping():
    # Route utilisée par le bot pour poser son cookie sur le bon domaine
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
