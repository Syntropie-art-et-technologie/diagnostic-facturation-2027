"""CLI du diagnostic de préparation à la facturation électronique 2027.

Usage : python3 cli.py evaluer data/exemple-profil.json
        python3 cli.py evaluer profil.json --md rapport.md --html rapport.html
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from diagnostic import rapport, scoring  # noqa: E402


def charger_profil(chemin: str) -> tuple[dict, dict]:
    donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
    return donnees.get("structure", {}), donnees.get("reponses", {})


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Diagnostic de préparation à la facturation électronique — Syntropie")
    sous = parser.add_subparsers(dest="commande", required=True)
    p = sous.add_parser("evaluer")
    p.add_argument("profil")
    p.add_argument("--md", help="Chemin du rapport Markdown à écrire")
    p.add_argument("--html", help="Chemin du rapport HTML à écrire")
    args = parser.parse_args()

    structure, reponses = charger_profil(args.profil)
    resultat = scoring.evaluer(reponses)
    md = rapport.rapport_markdown(structure, resultat)
    if args.md:
        Path(args.md).write_text(md, encoding="utf-8")
        print(f"Rapport Markdown : {args.md}")
    if args.html:
        Path(args.html).write_text(rapport.rapport_html(structure, resultat), encoding="utf-8")
        print(f"Rapport HTML : {args.html}")
    if not args.md and not args.html:
        print(md)
    else:
        for r in resultat["axes"].values():
            if r["statut"] == "inconnu":
                print(f"{r['titre']} : inconnu ({len(r['manquantes'])} réponses manquantes)")
            else:
                print(f"{r['titre']} : {r['score']}/100 — {r['niveau']}")
        print("Score global :", resultat["score_global"]
              if resultat["score_global"] is not None else "non calculé (axe inconnu)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
