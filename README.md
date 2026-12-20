# diagnostic-facturation-2027 — savoir où l'on en est avant l'échéance du 1er septembre 2027

*Un projet du laboratoire public de [Syntropie](https://syntropie.netlify.app), agence de production et d'ingénierie culturelle — Paris.*
*Contact : syntropie.art@gmail.com · GitHub : [Syntropie-art-et-technologie](https://github.com/Syntropie-art-et-technologie)*

---

## Français

### Ce que démontre ce projet

La demande systémique n° 8 du classement Syntropie 2027 —
**facturation électronique et automatisation financière** (84/100) —
sous sa forme d'entrée : un diagnostic de préparation que les TPE,
associations et structures culturelles peuvent remplir en quinze
minutes, et qui rend un état des lieux scoré et une feuille de route
datée.

Le cadre : la **réception** des factures électroniques est
obligatoire pour toutes les entreprises depuis le **1er septembre
2026** ; l'**émission** devient obligatoire au **1er septembre 2027**
pour les PME et microentreprises (grandes entreprises et ETI émettent
depuis 2026).

### Fonctionnalités

1. **Questionnaire structuré** — 15 questions en 5 axes : émission,
   réception, formats et mentions, plateforme agréée, archivage.
   Réponses : oui / en cours / non.
2. **Score de préparation par axe** — calculé uniquement sur des
   réponses complètes. **Une réponse manquante rend l'axe
   « inconnu »** : le diagnostic nomme ce qui manque au lieu
   d'inventer un chiffre, et le score global n'est pas calculé tant
   qu'un axe reste inconnu.
3. **Feuille de route datée générée** — diagnostic et choix au T1
   2027, intégration au T2, tests pendant l'été, démarrage au
   1er septembre 2027 ; chaque axe faible ou inconnu devient une
   action dans la phase qui le concerne.
4. **Rapports Markdown et HTML** — scores, niveaux, réserves et
   feuille de route, partageables avec l'expert-comptable.

### Architecture

```
diagnostic-facturation-2027/
├── diagnostic/
│   ├── questionnaire.py  # 5 axes, 15 questions, barème
│   ├── scoring.py        # scores, niveaux, feuille de route datée
│   └── rapport.py        # rapports Markdown et HTML
├── cli.py                # evaluer profil.json [--md …] [--html …]
├── data/                 # profil complet et profil partiel d'exemple (fictifs)
└── tests/                # 10 tests (unittest)
```

### Utilisation

Aucune dépendance (Python 3.10+, bibliothèque standard) :

```bash
python3 cli.py evaluer data/exemple-profil.json
python3 cli.py evaluer mon-profil.json --md rapport.md --html rapport.html
python3 -m unittest discover -s tests
```

Un profil est un simple JSON : une structure (nom, forme, taille) et
les réponses aux 15 questions, par identifiant (E1…A3).

### Écarts assumés

- Le diagnostic **prépare** les décisions : il ne se substitue ni à
  l'expert-comptable, ni aux textes officiels, ni au choix effectif
  d'une plateforme agréée — la feuille de route le dit dans chaque
  rapport.
- Le calendrier d'obligation dépend de la taille de la structure ;
  la question E3 du questionnaire vérifie précisément que l'échéance
  applicable est identifiée.
- Aucune connexion à une plateforme réelle : l'outil travaille hors
  ligne, sur le questionnaire seul.

---

## English

### What this project demonstrates

Systemic demand #8 in Syntropie's 2027 ranking — **electronic
invoicing and financial automation** (84/100) — in its entry form: a
readiness diagnostic that small businesses, associations and cultural
organisations can complete in fifteen minutes, returning a scored
assessment and a dated roadmap.

The framework (France): **receiving** electronic invoices has been
mandatory for all businesses since **1 September 2026**; **issuing**
becomes mandatory on **1 September 2027** for SMEs and micro-businesses.

### Features

1. **Structured questionnaire** — 15 questions across 5 axes: issuing, receiving, formats and mandatory mentions, approved platform, archiving.
2. **Per-axis readiness score** — computed only from complete answers. **A missing answer makes the axis "unknown"**: the diagnostic names what is missing instead of inventing a number, and no global score is computed while an axis is unknown.
3. **Generated dated roadmap** — diagnosis and choices in Q1 2027, integration in Q2, tests over the summer, go-live on 1 September 2027.
4. **Markdown and HTML reports** to share with the accountant.

### Usage

No dependencies (Python 3.10+, standard library):

```bash
python3 cli.py evaluer data/exemple-profil.json --md rapport.md --html rapport.html
python3 -m unittest discover -s tests   # 10 tests
```

### Stated limitations

The diagnostic prepares decisions; it replaces neither the
accountant nor the official texts, and it connects to no real
platform — it works offline, from the questionnaire alone.

---

*Syntropie — Paris, décembre 2026. Licence MIT.*
