# TP Séance 4 — Structures de données : la pharmacie du quartier

## Informations

- **Étudiant :** ANAGUE Yves
- **Classe :** Master 1 Data Science
- **École :** Institut Universitaire Saint Jean Ingénieur
- **Enseignant encadrant :** Ing. BOBIONGONO
- **Matière :** Computer Science Basics

## Contenu du travail

Ce dépôt contient le travail réalisé lors du TP de la séance 4, portant sur le
choix et la manipulation des structures de données Python : liste, tuple,
dictionnaire et ensemble, appliqués aux données réelles d'une pharmacie
(catalogue de 97 produits, 300 clients, 2018 lignes de vente).

### Niveau 1 — Socle

Sept questions du pharmacien, avec pseudo-code fourni :

- construction du catalogue sous forme de dictionnaire `code → (nom, prix, stock)` ;
- recherche du prix d'un produit (code absent → 0, sans `KeyError`) ;
- comptage des clients distincts avec un ensemble ;
- comptage des lignes de vente par jour ;
- chiffre d'affaires d'une journée ;
- produits en rupture de stock ;
- copie d'une liste avant suppression (sans modifier l'original).

### Niveau 2 — Approfondissement

Pseudo-code à rédiger soi-même, comptage par catégorie avec les dictionnaires :

- total dépensé par client ;
- quantités vendues par produit ;
- produit le plus vendu (maximum par boucle) ;
- clients fidèles (au moins n jours distincts) ;
- produits jamais vendus (différence d'ensembles) ;
- classement des ventes par jour ;
- détection des codes produits inconnus ;
- catalogue promotionnel sans modifier l'original.

### Niveau 3 — Défi

Questions ouvertes sur la performance et les structures :

- détection des ventes saisies en double, rapide sur 400 000 lignes ;
- mesure du temps de recherche `in` sur liste vs ensemble (complexité) ;
- produits achetés ensemble (paires de codes comme clés de dictionnaire) ;
- calcul du stock en fin de journée sans modifier le catalogue.

## Structure du dépôt

```
TP_seance04/
├── 04_structures_de_donnees.ipynb       # notebook du cours
├── demo_enigme2.py                      # démonstration d'aliasing
├── donnees/
│   ├── __init__.py
│   └── pharmacie.py                     # catalogue, clients, ventes
├── traces/                              # programmes à tracer à la main
├── tracer.py                            # traceur de programmes Python
└── exercices/
    ├── _verif.py                        # script de vérification
    ├── niveau1_socle.py
    ├── niveau2_approfondissement.py
    └── niveau3_defi.py
```

## Exécution

Depuis le dossier `exercices/` ou la racine du dépôt :

```bash
python exercices/niveau1_socle.py
python exercices/niveau2_approfondissement.py
python exercices/niveau3_defi.py
```

Le traceur s'utilise avec :

```bash
python tracer.py traces/trace_1_alias.py
```

Chaque script de vérification affiche le nombre de tests réussis.
