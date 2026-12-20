"""Questionnaire de préparation à la facturation électronique.

Cadre : réception des factures électroniques obligatoire pour toutes
les entreprises depuis le 1er septembre 2026 ; émission obligatoire
au 1er septembre 2027 pour les PME et microentreprises (les grandes
entreprises et ETI émettent depuis le 1er septembre 2026).

Réponses possibles : « oui » (2 points), « en_cours » (1 point),
« non » (0 point). Une question sans réponse rend son axe « inconnu » :
le diagnostic ne fabrique jamais un score à partir d'un vide.
"""

AXES = {
    "emission": {
        "titre": "Émission",
        "questions": {
            "E1": "Émettez-vous déjà des factures électroniques via une plateforme ?",
            "E2": "Votre outil de facturation peut-il produire un format structuré (Factur-X, UBL ou CII) ?",
            "E3": "L'échéance d'émission qui s'applique à votre structure est-elle identifiée et datée ?",
        },
    },
    "reception": {
        "titre": "Réception",
        "questions": {
            "R1": "Recevez-vous déjà vos factures fournisseurs en format électronique (obligation en vigueur depuis le 1er septembre 2026) ?",
            "R2": "Le traitement des factures reçues (validation, paiement, classement) est-il organisé pour ces formats ?",
            "R3": "Vos principaux fournisseurs sont-ils identifiés dans l'annuaire des entreprises ?",
        },
    },
    "formats": {
        "titre": "Formats et mentions",
        "questions": {
            "F1": "La distinction entre PDF simple et facture électronique structurée est-elle claire pour vos équipes ?",
            "F2": "Les nouvelles mentions obligatoires (SIREN de l'acheteur, adresse de livraison, catégorie d'opération) sont-elles intégrées à vos modèles ?",
            "F3": "Le e-reporting de vos opérations hors facturation électronique est-il identifié, s'il vous concerne ?",
        },
    },
    "plateforme": {
        "titre": "Plateforme agréée",
        "questions": {
            "P1": "Avez-vous choisi votre voie de réception et d'émission : plateforme agréée ou portail public de facturation ?",
            "P2": "Votre structure est-elle inscrite dans l'annuaire avec ses choix de plateforme ?",
            "P3": "Un contrat, un devis ou une inscription est-il signé avec la plateforme retenue ?",
        },
    },
    "archivage": {
        "titre": "Archivage",
        "questions": {
            "A1": "Vos factures électroniques sont-elles archivées avec une garantie d'intégrité (archivage à valeur probante, 10 ans) ?",
            "A2": "Pouvez-vous restituer une facture archivée, lisible, à la demande (contrôle, expert-comptable) ?",
            "A3": "La sauvegarde de l'archive est-elle dupliquée et son intégrité vérifiée périodiquement ?",
        },
    },
}

POINTS = {"oui": 2, "en_cours": 1, "non": 0}
REPONSES_VALIDES = set(POINTS)
