"""Scoring par axe et feuille de route datée.

Règle d'honnêteté du diagnostic : un axe dont une question reste sans
réponse est rendu « inconnu », avec le nombre de réponses manquantes —
jamais un score estimé à la place du vide.
"""
from __future__ import annotations

from .questionnaire import AXES, POINTS


def evaluer_axe(reponses: dict, axe: str) -> dict:
    questions = AXES[axe]["questions"]
    manquantes = [q for q in questions if q not in reponses]
    invalides = [q for q in questions
                 if q in reponses and reponses[q] not in POINTS]
    if invalides:
        raise ValueError(
            f"Axe {axe} : réponses invalides pour {', '.join(invalides)} "
            f"(valeurs admises : oui, en_cours, non).")
    if manquantes:
        return {"axe": axe, "titre": AXES[axe]["titre"], "statut": "inconnu",
                "score": None, "manquantes": manquantes}
    obtenu = sum(POINTS[reponses[q]] for q in questions)
    maximum = 2 * len(questions)
    score = round(100 * obtenu / maximum)
    if score >= 80:
        niveau = "prêt"
    elif score >= 50:
        niveau = "en progression"
    else:
        niveau = "à construire"
    return {"axe": axe, "titre": AXES[axe]["titre"], "statut": "évalué",
            "score": score, "niveau": niveau, "manquantes": []}


def evaluer(reponses: dict) -> dict:
    axes = {axe: evaluer_axe(reponses, axe) for axe in AXES}
    connus = [a["score"] for a in axes.values() if a["score"] is not None]
    global_ = round(sum(connus) / len(connus)) if len(connus) == len(axes) else None
    return {"axes": axes, "score_global": global_,
            "axes_inconnus": [a for a, r in axes.items() if r["statut"] == "inconnu"]}


# Actions de feuille de route par axe et par état.
ACTIONS = {
    "inconnu": "Compléter le diagnostic de l'axe {titre} : {n} réponse(s) manquante(s), aucun score ne peut être posé.",
    "a_construire": "Construire l'axe {titre} (score {score}/100) : repartir des obligations et des outils en place.",
    "en_progression": "Achever l'axe {titre} (score {score}/100) : fermer les chantiers ouverts avant les tests.",
    "pret": "Axe {titre} prêt ({score}/100) : le maintenir et le documenter pour le démarrage.",
}

# Affectation des axes aux phases datées de la feuille de route.
PHASES = [
    ("T1 2027 — Diagnostic et choix (janvier à mars 2027)",
     ["plateforme"],
     "Identifier l'échéance applicable à la structure, compléter ce diagnostic, choisir la plateforme agréée ou le portail public."),
    ("T2 2027 — Intégration (avril à juin 2027)",
     ["formats", "emission", "reception"],
     "Connecter l'outil de facturation à la plateforme, intégrer les formats structurés et les mentions obligatoires, organiser la réception."),
    ("Été 2027 — Tests (juillet et août 2027)",
     ["archivage"],
     "Émettre et recevoir des factures de test, vérifier l'archivage à valeur probante et la restitution, corriger avant l'échéance."),
    ("1er septembre 2027 — Démarrage",
     [],
     "Émission obligatoire pour les PME et microentreprises : bascule complète, réception déjà obligatoire depuis le 1er septembre 2026."),
]


def feuille_de_route(resultat: dict) -> list[dict]:
    phases = []
    for titre, axes_concernes, cap in PHASES:
        actions = [cap]
        for axe in axes_concernes:
            r = resultat["axes"][axe]
            if r["statut"] == "inconnu":
                actions.append(ACTIONS["inconnu"].format(titre=r["titre"], n=len(r["manquantes"])))
            elif r["niveau"] == "à construire":
                actions.append(ACTIONS["a_construire"].format(titre=r["titre"], score=r["score"]))
            elif r["niveau"] == "en progression":
                actions.append(ACTIONS["en_progression"].format(titre=r["titre"], score=r["score"]))
            else:
                actions.append(ACTIONS["pret"].format(titre=r["titre"], score=r["score"]))
        phases.append({"phase": titre, "actions": actions})
    return phases
