"""NIVEAU 1 — SOCLE (pour tout le monde) : la mission « pharmacie du quartier »

Le pharmacien a exporté les données de sa caisse (fichier donnees/pharmacie.py) :
    catalogue : liste de tuples (code_produit, nom, prix_fcfa, stock)
    ventes    : liste de tuples (date, code_client, code_produit, quantite)
Il vous pose des questions, une par fonction.

Pour chaque fonction :
  1. Sur PAPIER, d'abord : quelle structure (liste, tuple, dictionnaire, ensemble) et pourquoi ?
     Une phrase suffit. Recopiez-la ensuite dans la ligne « # Structure : » de la fonction.
  2. Traduisez le PSEUDO-CODE en Python, à la place de
         raise NotImplementedError

Vérification, dans le terminal, depuis le dossier kit_seance04 :
    python exercices/niveau1_socle.py
(sur macOS : python3 exercices/niveau1_socle.py)

Rappel : une boucle peut « déballer » un tuple directement :
    for date, client, produit, quantite in ventes:
        ...
Rappel de la règle d'équipe : on choisit la structure ensemble, sur papier, puis chacun code
sur sa machine, et on compare les solutions avant de passer à la question suivante.
"""


def construire_catalogue(catalogue):
    """Question 1. « Je veux retrouver un produit à partir de son code, sans tout relire. »

    Renvoie un DICTIONNAIRE : code_produit → (nom, prix, stock).
    # Structure : dictionnaire, pour un accès direct par code produit

    PSEUDO-CODE
        cat ← dictionnaire vide
        POUR CHAQUE (code, nom, prix, stock) DANS catalogue FAIRE
            cat[code] ← (nom, prix, stock)
        FIN POUR
        RENVOYER cat

    Exemple : construire_catalogue([("PARA500", "Paracétamol 500 mg", 250, 33)])
              renvoie {"PARA500": ("Paracétamol 500 mg", 250, 33)}
    """
    cat = {}
    for code, nom, prix, stock in catalogue:
        cat[code] = (nom, prix, stock)
    return cat


def prix_de(cat, code):
    """Question 2. « Combien coûte ce produit ? »

    cat est le dictionnaire de la question 1. Renvoie le prix du produit,
    ou 0 si le code n'est pas dans le catalogue (sans provoquer d'erreur).

    PSEUDO-CODE
        SI code DANS cat ALORS
            RENVOYER cat[code][1]          (le prix est en position 1 du tuple)
        SINON
            RENVOYER 0
        FIN SI

    Exemple : prix_de(cat, "PARA500") renvoie 250
    Attention : cat["ASPI500"] provoque une KeyError, car ce code n'existe pas.
    """
    if code in cat:
        return cat[code][1]
    return 0


def clients_distincts(ventes):
    """Question 3. « Combien de clients différents sont venus ce mois-ci ? »

    Renvoie l'ENSEMBLE des codes clients présents dans les ventes.
    # Structure : ensemble (set), pour ne garder que les clients distincts

    PSEUDO-CODE
        clients ← ensemble vide            (en Python : set(), et non {})
        POUR CHAQUE (date, client, produit, quantite) DANS ventes FAIRE
            ajouter client à clients       (en Python : clients.add(client))
        FIN POUR
        RENVOYER clients

    Exemple : avec 3 ventes des clients "C01", "C02", "C01", on obtient {"C01", "C02"}.
    """
    clients = set()
    for date, client, produit, quantite in ventes:
        clients.add(client)
    return clients


def nombre_ventes_du_jour(ventes, date):
    """Question 4. « Combien de lignes de vente le 3 novembre ? »

    PSEUDO-CODE
        compteur ← 0
        POUR CHAQUE vente DANS ventes FAIRE
            SI vente[0] = date ALORS compteur ← compteur + 1
        FIN POUR
        RENVOYER compteur

    Exemple : nombre_ventes_du_jour(ventes, "2026-11-03")
    """
    compteur = 0
    for vente in ventes:
        if vente[0] == date:
            compteur = compteur + 1
    return compteur


def chiffre_affaires_du_jour(ventes, cat, date):
    """Question 5. « Combien ai-je encaissé ce jour-là ? »

    Pour chaque vente du jour : prix × quantité. Utilisez prix_de (question 2) :
    un produit absent du catalogue compte 0 F.

    PSEUDO-CODE
        total ← 0
        POUR CHAQUE (jour, client, produit, quantite) DANS ventes FAIRE
            SI jour = date ALORS
                total ← total + prix_de(cat, produit) × quantite
            FIN SI
        FIN POUR
        RENVOYER total
    """
    total = 0
    for jour, client, produit, quantite in ventes:
        if jour == date:
            total = total + prix_de(cat, produit) * quantite
    return total


def produits_en_rupture(cat):
    """Question 6. « Quels produits dois-je recommander ? » (stock à 0)

    Renvoie la LISTE des codes dont le stock vaut 0, dans l'ordre du catalogue.
    # Structure : liste, pour conserver l'ordre du catalogue

    PSEUDO-CODE
        rupture ← liste vide
        POUR CHAQUE code DANS cat FAIRE           (parcourir un dictionnaire donne ses clés)
            SI le stock de cat[code] = 0 ALORS ajouter code à la fin de rupture
        FIN POUR
        RENVOYER rupture
    """
    rupture = []
    for code in cat:
        if cat[code][2] == 0:
            rupture.append(code)
    return rupture


def stock_apres_vente(stock, produit):
    """Question 7. « Montre-moi le rayon après cette vente, mais ne touche pas à mon rayon. »

    stock est une liste de noms de produits. Renvoie une NOUVELLE liste, sans la
    première occurrence de produit. La liste stock reçue NE DOIT PAS changer.
    Si produit n'est pas dans la liste, renvoie une copie identique.

    PSEUDO-CODE
        nouveau ← une COPIE de stock               (stock.copy())
        SI produit DANS nouveau ALORS retirer produit de nouveau
        RENVOYER nouveau

    Attention : nouveau = stock ne fait PAS de copie. C'est une deuxième étiquette
    sur la même liste (énigme 1 du cours).
    """
    nouveau = stock.copy()
    if produit in nouveau:
        nouveau.remove(produit)
    return nouveau


if __name__ == "__main__":
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from _verif import verifier
    from donnees.pharmacie import catalogue, ventes

    def V():
        return list(ventes)  # une copie neuve pour chaque test

    def CAT():
        return {code: (nom, prix, stock) for code, nom, prix, stock in catalogue}

    def sans_toucher(liste, produit):
        avant = list(liste)
        resultat = stock_apres_vente(liste, produit)
        return (resultat, liste == avant, resultat is not liste)

    verifier("Niveau 1 — Socle", [
        ("construire_catalogue : petit exemple",
         lambda: construire_catalogue([("PARA500", "Paracétamol 500 mg", 250, 33)]),
         {"PARA500": ("Paracétamol 500 mg", 250, 33)}),
        ("construire_catalogue : type renvoyé", lambda: type(construire_catalogue(list(catalogue))).__name__, "dict"),
        ("construire_catalogue : 97 produits", lambda: len(construire_catalogue(list(catalogue))), 97),
        ("construire_catalogue : fiche de SROSAC",
         lambda: construire_catalogue(list(catalogue))["SROSAC"], ("Sels de réhydratation orale sachet", 150, 118)),
        ("prix_de(cat, 'PARA500')", lambda: prix_de(CAT(), "PARA500"), 250),
        ("prix_de(cat, 'AMOX1G')", lambda: prix_de(CAT(), "AMOX1G"), 1800),
        ("prix_de(cat, 'ASPI500')  (code absent)", lambda: prix_de(CAT(), "ASPI500"), 0),
        ("clients_distincts : petit exemple",
         lambda: clients_distincts([("d", "C01", "P", 1), ("d", "C02", "P", 1), ("d", "C01", "Q", 2)]), {"C01", "C02"}),
        ("clients_distincts : type renvoyé", lambda: type(clients_distincts(V())).__name__, "set"),
        ("clients_distincts : nombre de clients venus", lambda: len(clients_distincts(V())), 278),
        ("nombre_ventes_du_jour(ventes, '2026-11-03')", lambda: nombre_ventes_du_jour(V(), "2026-11-03"), 67),
        ("nombre_ventes_du_jour(ventes, '2026-11-15')  (jour fermé)", lambda: nombre_ventes_du_jour(V(), "2026-11-15"), 0),
        ("chiffre_affaires_du_jour : petit exemple",
         lambda: chiffre_affaires_du_jour([("d1", "C1", "PARA500", 2), ("d2", "C1", "PARA500", 1), ("d1", "C2", "AMOX1G", 1)], CAT(), "d1"), 2300),
        ("chiffre_affaires_du_jour(…, '2026-11-03')", lambda: chiffre_affaires_du_jour(V(), CAT(), "2026-11-03"), 163200),
        ("chiffre_affaires_du_jour(…, '2026-11-15')  (jour fermé)", lambda: chiffre_affaires_du_jour(V(), CAT(), "2026-11-15"), 0),
        ("produits_en_rupture", lambda: produits_en_rupture(CAT()),
         ["AMOXSIR", "ARTEENF", "SALBINH", "CEFT1G", "TDRPAL", "LAIT1", "MOUS2P", "INSULEN"]),
        ("stock_apres_vente : résultat, original intact, nouvel objet",
         lambda: sans_toucher(["Paracétamol", "Amoxicilline", "Ibuprofène"], "Amoxicilline"),
         (["Paracétamol", "Ibuprofène"], True, True)),
        ("stock_apres_vente : un seul retrait",
         lambda: sans_toucher(["Paracétamol", "Ibuprofène", "Paracétamol"], "Paracétamol"),
         (["Ibuprofène", "Paracétamol"], True, True)),
        ("stock_apres_vente : produit absent",
         lambda: sans_toucher(["Paracétamol"], "Quinine"), (["Paracétamol"], True, True)),
    ])
