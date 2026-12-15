"""Démonstration de l'énigme 2 (à lancer par l'enseignant) : « in » sur une liste ou sur un ensemble.

    python demo_enigme2.py

200 recherches (100 clients déjà venus, 100 nouveaux) dans n codes clients.
"""
import time

for n in [2_000, 20_000, 200_000]:
    liste = [f"C{i:07d}" for i in range(n)]
    ensemble = set(liste)
    cherches = [liste[(i * 7919) % n] for i in range(100)] + [f"N{i:07d}" for i in range(100)]

    debut = time.perf_counter()
    for c in cherches:
        c in liste
    t_liste = time.perf_counter() - debut

    debut = time.perf_counter()
    for c in cherches:
        c in ensemble
    t_ensemble = time.perf_counter() - debut

    print(f"n = {n:>7} : liste {t_liste * 1000:8.1f} ms    ensemble {t_ensemble * 1000:6.3f} ms")
