"""Rapports Markdown et HTML du diagnostic."""
from __future__ import annotations

import html

from .scoring import feuille_de_route


def _ligne_axe(r: dict) -> str:
    if r["statut"] == "inconnu":
        return (f"| {r['titre']} | **inconnu** | — | "
                f"{len(r['manquantes'])} réponse(s) manquante(s) ({', '.join(r['manquantes'])}) |")
    return f"| {r['titre']} | {r['score']}/100 | {r['niveau']} | — |"


def rapport_markdown(structure: dict, resultat: dict) -> str:
    md = [
        f"# Diagnostic facturation électronique 2027 — {structure.get('nom', 'Structure')}",
        "",
        f"**Forme :** {structure.get('forme', '—')} · **Taille :** {structure.get('taille', '—')}",
        "",
        "Cadre : réception obligatoire depuis le 1er septembre 2026 ; "
        "émission obligatoire au 1er septembre 2027 pour les PME et "
        "microentreprises.",
        "",
        "## Scores par axe",
        "",
        "| Axe | Score | Niveau | Réserve |",
        "|---|---|---|---|",
    ]
    for r in resultat["axes"].values():
        md.append(_ligne_axe(r))
    if resultat["score_global"] is not None:
        md += ["", f"**Score global : {resultat['score_global']}/100**"]
    else:
        md += ["", "**Score global : non calculé** — au moins un axe est inconnu "
                   f"({', '.join(resultat['axes_inconnus'])}). Le diagnostic se "
                   "complète avant tout chiffre global."]
    md += ["", "## Feuille de route datée", ""]
    for phase in feuille_de_route(resultat):
        md.append(f"### {phase['phase']}")
        md += [f"- {a}" for a in phase["actions"]]
        md.append("")
    md.append("*Diagnostic généré par l'outil Syntropie — il prépare les "
              "décisions, il ne se substitue ni à l'expert-comptable ni aux "
              "textes officiels.*")
    return "\n".join(md) + "\n"


def rapport_html(structure: dict, resultat: dict) -> str:
    nom = html.escape(structure.get("nom", "Structure"))
    lignes = []
    for r in resultat["axes"].values():
        if r["statut"] == "inconnu":
            lignes.append(f"<tr><td>{html.escape(r['titre'])}</td><td><strong>inconnu</strong></td>"
                          f"<td>{len(r['manquantes'])} réponse(s) manquante(s)</td></tr>")
        else:
            lignes.append(f"<tr><td>{html.escape(r['titre'])}</td><td>{r['score']}/100</td>"
                          f"<td>{html.escape(r['niveau'])}</td></tr>")
    phases = ""
    for phase in feuille_de_route(resultat):
        items = "".join(f"<li>{html.escape(a)}</li>" for a in phase["actions"])
        phases += f"<h3>{html.escape(phase['phase'])}</h3><ul>{items}</ul>"
    global_txt = (f"{resultat['score_global']}/100" if resultat["score_global"] is not None
                  else "non calculé — un axe au moins est inconnu")
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>Diagnostic facturation électronique 2027 — {nom}</title>
<style>
  body {{ font-family: system-ui, sans-serif; margin: 2rem auto; max-width: 48rem; padding: 0 1rem; background: #0b0e14; color: #e8ecf4; }}
  table {{ border-collapse: collapse; width: 100%; }} td, th {{ border: 1px solid #2b3a55; padding: 0.45rem 0.6rem; text-align: left; }}
  h1 {{ font-size: 1.35rem; }} .global {{ font-size: 1.1rem; }}
</style>
</head>
<body>
<h1>Diagnostic facturation électronique 2027 — {nom}</h1>
<p>Réception obligatoire depuis le 1er septembre 2026 ; émission obligatoire
au 1er septembre 2027 pour les PME et microentreprises.</p>
<table>
<tr><th>Axe</th><th>Score</th><th>Niveau / réserve</th></tr>
{''.join(lignes)}
</table>
<p class="global"><strong>Score global : {global_txt}</strong></p>
<h2>Feuille de route datée</h2>
{phases}
<p><em>Diagnostic généré par l'outil Syntropie — il prépare les décisions,
il ne se substitue ni à l'expert-comptable ni aux textes officiels.</em></p>
</body>
</html>
"""
