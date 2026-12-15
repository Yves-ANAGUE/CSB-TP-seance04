"""NIVEAU 3 — DÉFI : les questions difficiles du pharmacien

Ni pseudo-code ni indice détaillé. Pour chaque fonction, écrivez d'abord sur papier
la structure choisie et pourquoi, et estimez la complexité (O) de votre solution.

Vérification, depuis le dossier kit_seance04 :
    python exercices/niveau3_defi.py
"""

import time


def doublons_de_saisie(ventes):
    """Question 16. « Je crois que la caissière a parfois validé deux fois la même ligne. »

    Renvoie la liste des ventes (tuples) qui apparaissent plus d'une fois, chacune une seule fois,
    dans l'ordre de leur première apparition.
    Contrainte : votre solution doit rester rapide sur un million de ventes (pas de
    ventes.count(...) dans une boucle : pourquoi ?).
    """
    occurrences = {}
    for vente in ventes:
        occurrences[vente] = occurrences.get(vente, 0) + 1
    return [vente for vente in occurrences if occurrences[vente] > 1]


def comparer_recherche(n):
    """Question 17. « Mon neveu dit qu'une liste suffit pour vérifier si un client est connu. »

    1. Fabriquez n ventes avec generer_ventes(n, graine=1) (from donnees.pharmacie import generer_ventes).
    2. Construisez la LISTE des codes clients de ces ventes (avec répétitions), puis l'ENSEMBLE.
    3. Préparez 1000 codes à chercher : 500 présents, 500 absents (par exemple "X00001"…).
    4. Mesurez avec time.perf_counter() le temps des 1000 tests « code in liste »,
       puis celui des 1000 tests « code in ensemble ».
    Renvoie le tuple (temps_liste, temps_ensemble), en secondes.
    Ensuite, sur papier : essayez n = 10 000, 100 000, 1 000 000. Comment évolue chaque temps ?
    Reliez la réponse à la séance 3.
    """
    from donnees.pharmacie import generer_ventes

    v = generer_ventes(n, graine=1)
    liste_codes = [client for date, client, produit, quantite in v]
    ensemble_codes = set(liste_codes)
    presents = list(dict.fromkeys(liste_codes))[:500]
    absents = [f"X{i:05d}" for i in range(500)]
    recherches = presents + absents

    debut = time.perf_counter()
    for code in recherches:
        present = code in liste_codes
    temps_liste = time.perf_counter() - debut

    debut = time.perf_counter()
    for code in recherches:
        present = code in ensemble_codes
    temps_ensemble = time.perf_counter() - debut

    return temps_liste, temps_ensemble


def achetes_ensemble(ventes):
    """Question 18. « Quels produits mes clients achètent-ils ensemble ? »

    Un panier = les produits achetés par un même client un même jour.
    Renvoie un dictionnaire dont les clés sont des paires (code_a, code_b) avec code_a < code_b
    (ordre alphabétique) et les valeurs le nombre de paniers qui contiennent les deux produits.
    Pourquoi une paire peut-elle être une clé de dictionnaire si c'est un tuple, mais pas si c'est une liste ?
    """
    paniers = {}
    for date, client, produit, quantite in ventes:
        cle = (client, date)
        if cle not in paniers:
            paniers[cle] = set()
        paniers[cle].add(produit)

    ensemble = {}
    for panier in paniers.values():
        codes = sorted(panier)
        for i in range(len(codes)):
            for j in range(i + 1, len(codes)):
                paire = (codes[i], codes[j])
                ensemble[paire] = ensemble.get(paire, 0) + 1
    return ensemble


def stock_apres_journee(cat, ventes, date):
    """Question 19. « Quel serait mon stock à la fin de cette journée ? »

    Renvoie un NOUVEAU dictionnaire, même forme que cat (code → (nom, prix, stock)), où le stock de chaque
    produit vendu ce jour-là est diminué des quantités vendues, sans descendre sous 0.
    Les produits absents du catalogue sont ignorés. cat NE DOIT PAS changer.
    """
    apres = {code: (nom, prix, stock) for code, (nom, prix, stock) in cat.items()}
    for jour, client, produit, quantite in ventes:
        if jour == date and produit in apres:
            nom, prix, stock = apres[produit]
            apres[produit] = (nom, prix, max(0, stock - quantite))
    return apres


if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from _verif import verifier
    from donnees.pharmacie import catalogue, ventes

    def V():
        return list(ventes)

    def CAT():
        return {code: (nom, prix, stock) for code, nom, prix, stock in catalogue}

    def doublons_rapide():
        gros = V() * 200  # environ 400 000 lignes, toutes en double
        debut = time.perf_counter()
        doublons_de_saisie(gros)
        return time.perf_counter() - debut < 2

    def comparaison():
        tl, te = comparer_recherche(20000)
        return (type(tl).__name__, type(te).__name__, tl > 10 * te)

    def stock_sans_toucher():
        cat = CAT()
        apres = stock_apres_journee(cat, V(), "2026-11-03")
        modifies = sum(1 for code in cat if apres[code][2] != cat[code][2])
        return (apres["PARA500"], cat["PARA500"], modifies, apres is not cat)

    verifier("Niveau 3 — Défi", [
        ("doublons_de_saisie : petit exemple",
         lambda: doublons_de_saisie([("d", "C1", "A", 1), ("d", "C2", "B", 1), ("d", "C1", "A", 1), ("d", "C1", "A", 1)]),
         [("d", "C1", "A", 1)]),
        ("doublons_de_saisie(ventes)", lambda: doublons_de_saisie(V()),
         [("2026-11-06", "C117", "LORA10", 3), ("2026-11-20", "C019", "GANTBOI", 2), ("2026-11-21", "C202", "PARA500", 2),
          ("2026-11-22", "C151", "AMOX500", 1), ("2026-11-28", "C183", "TRAM50", 3)]),
        ("doublons_de_saisie : rapide sur 400 000 lignes (moins de 2 s)", doublons_rapide, True),
        ("comparer_recherche(20000) : deux nombres, liste plus de 10 fois plus lente", comparaison, ("float", "float", True)),
        ("achetes_ensemble : petit exemple",
         lambda: achetes_ensemble([("d1", "C1", "B", 1), ("d1", "C1", "A", 1), ("d2", "C1", "A", 1), ("d1", "C2", "A", 1), ("d1", "C2", "B", 2)]),
         {("A", "B"): 2}),
        ("achetes_ensemble : nombre de paires", lambda: len(achetes_ensemble(V())), 738),
        ("achetes_ensemble : ARTEADU et PARA500", lambda: achetes_ensemble(V())[("ARTEADU", "PARA500")], 52),
        ("stock_apres_journee : PARA500 après, PARA500 intact, produits touchés, nouvel objet",
         stock_sans_toucher, (("Paracétamol 500 mg", 250, 22), ("Paracétamol 500 mg", 250, 33), 30, True)),
    ])
