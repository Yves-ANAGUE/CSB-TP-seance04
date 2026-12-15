"""NIVEAU 2 — APPROFONDISSEMENT : la mission continue

Cette fois, le pseudo-code n'est PAS donné. Avant de taper, sur papier :
  1. quelle structure (liste, tuple, dictionnaire, ensemble) et pourquoi ? Une phrase ;
  2. le pseudo-code, en quelques lignes.
Puis recopiez votre phrase dans la ligne « # Structure : » de la fonction.

Dans toutes les fonctions, cat est le dictionnaire code_produit → (nom, prix, stock)
de la question 1 du Socle, et ventes la liste de tuples (date, code_client, code_produit, quantite).

Vérification, depuis le dossier kit_seance04 :
    python exercices/niveau2_approfondissement.py

Deux outils utiles :
    d.get(cle, 0)            renvoie d[cle] si la clé existe, sinon 0 (pas de KeyError)
    a - b, a | b, a & b      différence, union, intersection de deux ensembles
Vous pouvez réutiliser vos fonctions du Socle en les recopiant ici.
"""


def prix_de(cat, code):
    """Le prix d'un produit, ou 0 s'il est inconnu (recopiez votre fonction du Socle)."""
    if code in cat:
        return cat[code][1]
    return 0


def total_par_client(ventes, cat):
    """Question 8. « Combien chaque client a-t-il dépensé ce mois-ci ? »

    Renvoie un dictionnaire code_client → total en FCFA (un produit inconnu compte 0 F).
    # Structure : ...
    Exemple : total_par_client(ventes, cat)["C042"] renvoie 5700
    """
    totaux = {}
    for date, client, produit, quantite in ventes:
        totaux[client] = totaux.get(client, 0) + prix_de(cat, produit) * quantite
    return totaux


def quantite_par_produit(ventes):
    """Question 9. « Combien d'unités de chaque produit ai-je vendues ? »

    Renvoie un dictionnaire code_produit → quantité totale vendue.
    # Structure : dictionnaire, pour compter par catégorie (code produit)
    """
    quantites = {}
    for date, client, produit, quantite in ventes:
        quantites[produit] = quantites.get(produit, 0) + quantite
    return quantites


def produit_le_plus_vendu(ventes):
    """Question 10. « Quel est mon produit le plus vendu (en quantité) ? »

    Renvoie le code du produit. Utilisez quantite_par_produit, puis cherchez le maximum
    avec une boucle, comme à la séance 2 (pas de sorted ni de max(..., key=...)).
    Le résultat va peut-être vous surprendre.
    """
    quantites = quantite_par_produit(ventes)
    meilleur = None
    for produit in quantites:
        if meilleur is None or quantites[produit] > quantites[meilleur]:
            meilleur = produit
    return meilleur


def clients_fideles(ventes, seuil):
    """Question 11. « Qui sont mes clients fidèles ? »

    Un client est fidèle s'il est venu au moins seuil JOURS DIFFÉRENTS dans le mois.
    Attention : un client qui achète 3 produits le même jour fait 3 lignes de vente,
    mais une seule visite.
    Renvoie l'ensemble des codes des clients fidèles.
    # Structure : ...
    Indice : un dictionnaire code_client → ensemble des jours de visite.
    """
    visites = {}
    for date, client, produit, quantite in ventes:
        if client not in visites:
            visites[client] = set()
        visites[client].add(date)
    fideles = set()
    for client in visites:
        if len(visites[client]) >= seuil:
            fideles.add(client)
    return fideles


def produits_jamais_vendus(cat, ventes):
    """Question 12. « Quels produits dorment sur mes étagères ? »

    Renvoie l'ensemble des codes du catalogue qui n'apparaissent dans aucune vente.
    # Structure : ensemble, pour la différence entre les codes du catalogue et ceux vendus
    Indice : set(cat) donne l'ensemble des clés d'un dictionnaire.
    """
    vendus = set()
    for date, client, produit, quantite in ventes:
        vendus.add(produit)
    return set(cat) - vendus


def ventes_par_jour(ventes):
    """Question 13. « Range-moi les ventes jour par jour. »

    Renvoie un dictionnaire date → liste des ventes de ce jour (les tuples complets,
    dans l'ordre d'origine). Un jour sans vente n'apparaît pas.
    # Structure : dictionnaire date → liste de ventes
    """
    par_jour = {}
    for vente in ventes:
        if vente[0] not in par_jour:
            par_jour[vente[0]] = []
        par_jour[vente[0]].append(vente)
    return par_jour


def codes_inconnus(ventes, cat):
    """Question 14. « Y a-t-il des ventes de produits qui ne sont plus au catalogue ? »

    Renvoie l'ensemble des codes produits vendus mais absents de cat.
    """
    vendus = set()
    for date, client, produit, quantite in ventes:
        vendus.add(produit)
    return vendus - set(cat)


def catalogue_en_promo(cat, codes, remise):
    """Question 15. « Prépare-moi le catalogue de la semaine promo, sans toucher au vrai. »

    Renvoie un NOUVEAU dictionnaire, identique à cat, sauf que les produits de la liste codes
    ont un prix diminué de remise % (arrondi au franc avec round). Un code absent de cat est ignoré.
    Le dictionnaire cat reçu NE DOIT PAS changer.
    Attention : promo = cat ne fait pas de copie. Et un tuple ne se modifie pas :
    il faut en fabriquer un nouveau, (nom, nouveau_prix, stock).
    """
    promo = {}
    for code in cat:
        nom, prix, stock = cat[code]
        if code in codes:
            prix = round(prix * (1 - remise / 100))
        promo[code] = (nom, prix, stock)
    return promo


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

    def promo_sans_toucher():
        cat = CAT()
        promo = catalogue_en_promo(cat, ["PARA500", "AMOX1G", "ASPI500"], 20)
        return (promo["PARA500"], promo["AMOX1G"], promo["IBU400"] == cat["IBU400"],
                cat["PARA500"], promo is not cat, len(promo))

    verifier("Niveau 2 — Approfondissement", [
        ("prix_de(cat, 'ASPI500')  (code absent)", lambda: prix_de(CAT(), "ASPI500"), 0),
        ("total_par_client : type renvoyé", lambda: type(total_par_client(V(), CAT())).__name__, "dict"),
        ("total_par_client : C042 (avec un produit inconnu)", lambda: total_par_client(V(), CAT())["C042"], 5700),
        ("total_par_client : C117", lambda: total_par_client(V(), CAT())["C117"], 86600),
        ("total_par_client : nombre de clients", lambda: len(total_par_client(V(), CAT())), 278),
        ("quantite_par_produit : PARA500", lambda: quantite_par_produit(V())["PARA500"], 567),
        ("quantite_par_produit : nombre de produits vendus", lambda: len(quantite_par_produit(V())), 86),
        ("produit_le_plus_vendu : petit exemple",
         lambda: produit_le_plus_vendu([("d", "C1", "A", 2), ("d", "C2", "B", 1), ("d", "C3", "B", 3)]), "B"),
        ("produit_le_plus_vendu(ventes)", lambda: produit_le_plus_vendu(V()), "SROSAC"),
        ("clients_fideles : même jour = une visite",
         lambda: clients_fideles([("d1", "C1", "A", 1), ("d1", "C1", "B", 1), ("d1", "C1", "C", 1), ("d2", "C2", "A", 1)], 2), set()),
        ("clients_fideles : type renvoyé", lambda: type(clients_fideles(V(), 5)).__name__, "set"),
        ("clients_fideles(ventes, 5) : combien", lambda: len(clients_fideles(V(), 5)), 43),
        ("clients_fideles(ventes, 10)", lambda: clients_fideles(V(), 10),
         {"C003", "C016", "C035", "C050", "C053", "C063", "C087", "C105", "C110", "C117", "C129", "C141", "C151",
          "C152", "C153", "C161", "C167", "C196", "C198", "C211", "C225", "C228", "C229", "C241", "C281"}),
        ("produits_jamais_vendus", lambda: produits_jamais_vendus(CAT(), V()),
         {"CHLP4", "COLLFL", "GLIB5", "HCTZ25", "INSURAP", "IVER3", "MAGNCP", "NYSTSUS", "PERMCRE", "PRAZ600", "PROMSIR", "THERDIG"}),
        ("ventes_par_jour : nombre de jours", lambda: len(ventes_par_jour(V())), 29),
        ("ventes_par_jour : le 3 novembre", lambda: len(ventes_par_jour(V())["2026-11-03"]), 67),
        ("ventes_par_jour : première vente du 3 novembre",
         lambda: ventes_par_jour(V())["2026-11-03"][0], ("2026-11-03", "C280", "PARA500", 1)),
        ("ventes_par_jour : le 15 (fermé) est absent", lambda: "2026-11-15" in ventes_par_jour(V()), False),
        ("codes_inconnus", lambda: codes_inconnus(V(), CAT()), {"ASPI500"}),
        ("catalogue_en_promo : prix, original intact, nouvel objet",
         promo_sans_toucher,
         (("Paracétamol 500 mg", 200, 33), ("Amoxicilline 1 g", 1440, 29), True, ("Paracétamol 500 mg", 250, 33), True, 97)),
    ])
