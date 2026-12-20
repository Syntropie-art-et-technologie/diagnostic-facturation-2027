"""Tests du diagnostic : scores sur profils types, cas limites, rapports."""
import json
import sys
import unittest
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE))

from diagnostic import rapport, scoring  # noqa: E402

COMPLET = json.loads((RACINE / "data" / "exemple-profil.json").read_text(encoding="utf-8"))
PARTIEL = json.loads((RACINE / "data" / "profil-partiel.json").read_text(encoding="utf-8"))


class TestProfilComplet(unittest.TestCase):
    def setUp(self):
        self.resultat = scoring.evaluer(COMPLET["reponses"])

    def test_scores_par_axe_calcules_a_la_main(self):
        axes = self.resultat["axes"]
        self.assertEqual(axes["emission"]["score"], 50)    # 0+1+2 sur 6
        self.assertEqual(axes["reception"]["score"], 17)   # 1+0+0 sur 6
        self.assertEqual(axes["formats"]["score"], 50)     # 2+0+1 sur 6
        self.assertEqual(axes["plateforme"]["score"], 17)  # 1+0+0 sur 6
        self.assertEqual(axes["archivage"]["score"], 17)   # 0+1+0 sur 6

    def test_niveaux(self):
        axes = self.resultat["axes"]
        self.assertEqual(axes["emission"]["niveau"], "en progression")
        self.assertEqual(axes["reception"]["niveau"], "à construire")

    def test_score_global(self):
        self.assertEqual(self.resultat["score_global"], 30)  # moyenne de 50,17,50,17,17
        self.assertEqual(self.resultat["axes_inconnus"], [])

    def test_profil_parfait(self):
        reponses = {q: "oui" for axe in scoring.AXES.values() for q in axe["questions"]}
        resultat = scoring.evaluer(reponses)
        self.assertEqual(resultat["score_global"], 100)
        self.assertTrue(all(a["niveau"] == "prêt" for a in resultat["axes"].values()))


class TestProfilPartiel(unittest.TestCase):
    def setUp(self):
        self.resultat = scoring.evaluer(PARTIEL["reponses"])

    def test_axes_inconnus_jamais_scores(self):
        axes = self.resultat["axes"]
        self.assertEqual(axes["plateforme"]["statut"], "inconnu")
        self.assertIsNone(axes["plateforme"]["score"])
        self.assertEqual(axes["archivage"]["statut"], "inconnu")
        self.assertEqual(len(axes["archivage"]["manquantes"]), 3)

    def test_pas_de_score_global_avec_un_axe_inconnu(self):
        self.assertIsNone(self.resultat["score_global"])
        self.assertEqual(set(self.resultat["axes_inconnus"]), {"plateforme", "archivage"})

    def test_reponse_invalide_rejetee(self):
        reponses = dict(PARTIEL["reponses"])
        reponses["E1"] = "peut-être"
        with self.assertRaises(ValueError):
            scoring.evaluer(reponses)


class TestRapports(unittest.TestCase):
    def test_rapport_markdown_complet(self):
        resultat = scoring.evaluer(COMPLET["reponses"])
        md = rapport.rapport_markdown(COMPLET["structure"], resultat)
        for attendu in ("# Diagnostic facturation électronique 2027",
                        "Score global : 30/100", "1er septembre 2027",
                        "T1 2027", "T2 2027", "Été 2027"):
            self.assertIn(attendu, md)

    def test_rapport_markdown_partiel_sans_invention(self):
        resultat = scoring.evaluer(PARTIEL["reponses"])
        md = rapport.rapport_markdown(PARTIEL["structure"], resultat)
        self.assertIn("Score global : non calculé", md)
        self.assertIn("**inconnu**", md)

    def test_rapport_html(self):
        resultat = scoring.evaluer(COMPLET["reponses"])
        page = rapport.rapport_html(COMPLET["structure"], resultat)
        self.assertIn("<table>", page)
        self.assertIn("Feuille de route", page)
        self.assertIn("La Traverse des Brumes", page)


if __name__ == "__main__":
    unittest.main()
