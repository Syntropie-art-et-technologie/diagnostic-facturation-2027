# Résultats d'exécution — diagnostic-facturation-2027

Exécutions réelles du 20 décembre 2026 (Python 3.12.3).

## Tests

```
$ python3 -m unittest discover -s tests
Ran 10 tests in 0.001s
OK
```

10 tests : scores par axe recalculés à la main sur le profil complet,
niveaux, score global (30/100), profil parfait à 100/100, axes
inconnus jamais scorés sur le profil partiel, score global refusé
avec un axe inconnu, réponse invalide rejetée, rapports Markdown
(complet et partiel) et HTML.

## Profil complet d'exemple (association culturelle fictive)

```
$ python3 cli.py evaluer data/exemple-profil.json --md rapport.md --html rapport.html
Émission : 50/100 — en progression
Réception : 17/100 — à construire
Formats et mentions : 50/100 — en progression
Plateforme agréée : 17/100 — à construire
Archivage : 17/100 — à construire
Score global : 30
```

## Profil partiel d'exemple (microentreprise fictive, réponses manquantes)

L'axe plateforme (1 réponse sur 3) et l'axe archivage (0 réponse sur
3) ressortent **inconnu**, avec leurs réponses manquantes nommées ;
le score global n'est pas calculé ; la feuille de route datée
(T1 2027, T2 2027, été 2027, démarrage au 1er septembre 2027)
transforme chaque axe faible ou inconnu en action datée.
