"""Écrit une version en texte simple de la carte, lisible par les IA (ChatGPT, Claude, etc.).

Le site principal construit son contenu avec du JavaScript, que les IA n'exécutent en général pas.
Appelé par build.py à chaque mise à jour. Produit, dans ia/ :
- index.html : mode d'emploi et liens vers les 14 compétences
- C01.html à C14.html : une page courte par compétence
- carte-competences.txt : tout en un seul fichier, à déposer dans un GPT

Volontairement absents : les rapports personnels et les niveaux de chacun (décision du 2026-12-27).
"""

import html
from pathlib import Path

ADRESSE = "https://1000xo.github.io/carte-competences/"
TYPES = {"LI": "lecture individuelle", "AR": "article réflexif", "SF": "session de formation"}
ETAPES = {"validee": "validée", "encours": "en cours", "annoncee": "annoncée ou à venir"}


def ligne(r):
    """Une ressource : (titre, détails)."""
    details = [TYPES[r["type"]]]
    if r["personnes"]:
        details.append(("responsables : " if r["type"] == "SF" else "par ") + ", ".join(r["personnes"]))
    if r["experts"]:
        details.append("avec " + ", ".join(r["experts"]))
    details.append("suivie" if r["type"] == "SF" and r["etape"] == "validee" else ETAPES[r["etape"]])
    if r["date"]:
        details.append(r["date"][:10])
    return " ".join(r["titre"].split()), ", ".join(details)


def groupes(c, donnees):
    """Les branches de la compétence avec leurs ressources, puis les ressources rangées dans aucune branche."""
    par_id = {r["id"]: r for r in donnees["ressources"]}
    sortie, vues = [], set()
    for b in donnees["arbres"].get(c["id"], []):
        vues.update(b["res"])
        sortie.append((b["n"], b["d"], [par_id[i] for i in b["res"]]))
    reste = [r for r in donnees["ressources"] if c["id"] in r["competences"] and r["id"] not in vues]
    if reste:
        sortie.append(("Autres ressources de la compétence", "Rattachées à la compétence, mais rangées dans aucune branche.", reste))
    return sortie


def page(titre, corps):
    return ('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f"<title>{html.escape(titre)}</title>\n</head>\n<body>\n" + "\n".join(corps) + "\n</body>\n</html>\n")


def ecrire(donnees, ici):
    # Fiches encore au modèle vide de Notion : rien d'utile à lire
    vides = {r["id"] for r in donnees["ressources"] if r["titre"].startswith("Titre du livre, auteur")}
    donnees = {**donnees, "ressources": [r for r in donnees["ressources"] if r["id"] not in vides],
               "arbres": {c: [{**b, "res": [i for i in b["res"] if i not in vides]} for b in bs] for c, bs in donnees["arbres"].items()}}
    dossier = Path(ici) / "ia"
    dossier.mkdir(exist_ok=True)
    e = html.escape
    intro = ("Les 14 compétences de l'équipe Sedniner (Team Academy), leurs branches et les ressources de l'équipe : "
             "lectures individuelles (LI), articles réflexifs (AR) et sessions de formation (SF). "
             "Une branche sans ressource est un trou à combler.")
    maj = f"Données Notion du {donnees['export']}."
    accueil = ["<h1>Carte des compétences, version texte pour les IA</h1>", f"<p>{e(intro)}</p>", f"<p>{e(maj)}</p>",
               "<p>Ouvre la page de la compétence qui t'intéresse :</p>", "<ul>"]
    md = ["# Carte des compétences", "", intro, "", maj, ""]
    for c in donnees["competences"]:
        nom = f"Compétence {int(c['num'])} : {c['nom']}"
        accueil.append(f'<li><a href="{ADRESSE}ia/{c["id"]}.html">{e(nom)}</a></li>')
        corps = [f"<h1>{e(nom)}</h1>", f"<p>{e(maj)}</p>"]
        md += [f"## {nom}", ""]
        for n, d, res in groupes(c, donnees):
            corps += [f"<h2>{e(n)}</h2>", f"<p>{e(d)}</p>"]
            md += [f"### {n}", "", d, ""]
            if not res:
                corps.append("<p>Aucune ressource pour l'instant.</p>")
                md += ["Aucune ressource pour l'instant.", ""]
                continue
            corps.append("<ul>")
            for r in res:
                t, det = ligne(r)
                lien = r["notion"]
                corps.append("<li>" + (f'<a href="{e(lien)}">{e(t)}</a>' if lien else e(t)) + f" ({e(det)})</li>")
                md.append(f"- {t} ({det})" + (f" : {lien}" if lien else ""))
            corps.append("</ul>")
            md.append("")
        corps.append(f'<p><a href="{ADRESSE}ia/">Toutes les compétences</a></p>')
        (dossier / f"{c['id']}.html").write_text(page(nom, corps), encoding="utf-8", newline="\n")
    accueil += ["</ul>", f'<p><a href="{ADRESSE}ia/carte-competences.txt">Tout en un seul fichier</a></p>']
    (dossier / "index.html").write_text(page("Carte des compétences, version texte", accueil), encoding="utf-8", newline="\n")
    (dossier / "carte-competences.txt").write_text("\n".join(md), encoding="utf-8", newline="\n")
