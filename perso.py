# Rapports personnels : prépare les niveaux de chacun pour l'onglet « Rapports » du site.
#
# Depuis le 2026-12-20, les niveaux sont en clair : tout le monde voit le rapport de tout le monde
# (décision de Léon, transparence dans l'équipe). Lit ../perso/niveaux-personnes.json, puis écrit :
#   - perso.json (dans le site) : nom, niveaux de départ et visés de chacun ;
#   - ../perso/liens.md : l'ancien lien personnel de chacun, qui continue de marcher.
# L'« id » de chaque entrée vient de l'ancien jeton : il sert seulement à ouvrir les anciens liens.
# Après ce script, relancer python build.py.
import hashlib, json, secrets
from pathlib import Path

ICI = Path(__file__).parent
SOURCE = ICI.parent / "perso" / "niveaux-personnes.json"
LIENS = ICI.parent / "perso" / "liens.md"
SORTIE = ICI / "perso.json"
SITE = "https://carte-competences.vercel.app/"
ALPHABET = "abcdefghjkmnpqrstuvwxyz23456789"


def main():
    src = json.loads(SOURCE.read_text(encoding="utf-8"))
    entrees, lignes = [], []
    for p in src["personnes"]:
        if not p.get("jeton"):
            p["jeton"] = "".join(secrets.choice(ALPHABET) for _ in range(16))
        jeton = p["jeton"]
        ident = hashlib.sha256(("id:" + jeton).encode()).hexdigest()[:24]
        entrees.append({"id": ident, **{k: p[k] for k in ("nom", "nomSite", "depart", "vise")}})
        lignes.append(f"- {p['nom']} : {SITE}#moi={jeton}")
    # Moyenne de départ de l'équipe par compétence : chiffre public, sans noms
    n = len(src["personnes"])
    moy = [round(sum(int(q["depart"][i]) for q in src["personnes"]) / n, 2) for i in range(14)]
    (ICI / "equipe-depart.json").write_text(json.dumps(moy), encoding="utf-8")
    SOURCE.write_text(json.dumps(src, ensure_ascii=False, indent=1), encoding="utf-8")
    entrees.sort(key=lambda e: e["nom"])
    SORTIE.write_text(json.dumps(entrees, ensure_ascii=False), encoding="utf-8")
    LIENS.write_text(
        "Origine : liens créés par site/perso.py, à partir des niveaux du questionnaire Tally.\n"
        "Date : 2026-12-19, régénéré à chaque lancement du script (les jetons ne changent pas).\n"
        "Utilité : l'ancien lien personnel de chacun vers son rapport. Depuis le 2026-12-20, tous les rapports sont aussi dans l'onglet « Rapports » du site.\n\n"
        "# Liens personnels\n\n" + "\n".join(lignes) + "\n",
        encoding="utf-8",
    )
    print(f"{len(entrees)} rapports personnels dans perso.json, anciens liens dans {LIENS}")


if __name__ == "__main__":
    main()
