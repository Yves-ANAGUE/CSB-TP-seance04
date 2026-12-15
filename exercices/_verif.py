"""Petit outil de vérification automatique des exercices.

Vous n'avez PAS besoin de modifier ce fichier.
Il exécute vos fonctions avec des exemples et affiche si le résultat est correct.
"""

import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def verifier(nom_exercice, tests):
    """tests : liste de (description, fonction_sans_argument, resultat_attendu)."""
    print()
    print("=" * 60)
    print(f"  Vérification : {nom_exercice}")
    print("=" * 60)
    reussis = 0
    a_faire = 0
    for description, appel, attendu in tests:
        try:
            obtenu = appel()
        except NotImplementedError:
            print(f"  [ .. ] {description} -> pas encore fait")
            a_faire += 1
            continue
        except Exception as erreur:  # on montre l'erreur sans arrêter les autres tests
            print(f"  [ XX ] {description} -> ERREUR : {type(erreur).__name__} : {erreur}")
            continue
        if isinstance(attendu, float) and isinstance(obtenu, (int, float)):
            ok = abs(obtenu - attendu) < 0.01
        else:
            ok = obtenu == attendu
        if ok:
            print(f"  [ OK ] {description}")
            reussis += 1
        else:
            print(f"  [ XX ] {description}")
            print(f"         attendu : {attendu!r}")
            print(f"         obtenu  : {obtenu!r}")
    total = len(tests)
    print("-" * 60)
    print(f"  Résultat : {reussis}/{total} tests réussis", end="")
    if a_faire:
        print(f" ({a_faire} pas encore commencés)")
    else:
        print()
    if reussis == total:
        print("  Bravo ! Tout est correct. Passez au niveau suivant.")
    print()
