"""TRACEUR — exécute un programme Python pas à pas et affiche son tableau de trace.

C'est une version hors ligne (et simplifiée) de pythontutor.com : pas besoin d'Internet.

Utilisation, dans le terminal, depuis le dossier kit_seance03 :
    python tracer.py traces/trace_3_pile.py
(sur macOS : python3 tracer.py traces/trace_3_pile.py)

Pour chaque ligne exécutée, le traceur affiche :
    - le numéro et le texte de la ligne ;
    - la valeur des variables APRÈS l'exécution de cette ligne
      (une étoile * signale les variables qui viennent de changer) ;
    - ce que la ligne affiche, s'il y a un print().

Pour les fonctions, il affiche aussi :
    → appel f(n=3)      quand on entre dans la fonction f, avec ses paramètres ;
    ← f renvoie 6       quand on en sort, avec la valeur renvoyée.
Chaque appel imbriqué est décalé un peu plus vers la droite : le décalage
montre la PILE D'APPELS (les fonctions en cours, qui attendent une réponse).

Attention : le traceur ne fonctionne pas avec input(). Écrivez les valeurs
directement dans le programme.

Faites d'abord la trace À LA MAIN, sur papier. Utilisez ensuite le traceur
pour vérifier : c'est comme regarder le corrigé, ça ne sert que si on a cherché avant !

Vous n'avez PAS besoin de comprendre le code de ce fichier (il utilise des notions
avancées que nous verrons plus tard).
"""

import io
import sys
from pathlib import Path
from types import FunctionType, ModuleType

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

MAX_ETAPES = 300  # au-delà : probablement une boucle infinie
MAX_PROFONDEUR = 50  # au-delà : probablement une récursion sans cas de base


class BoucleInfinie(Exception):
    pass


class RecursionTropProfonde(Exception):
    pass


def variables_visibles(frame):
    """Les variables « de l'élève » : on cache modules, fonctions et noms spéciaux."""
    res = {}
    for nom, val in frame.f_locals.items():
        if nom.startswith("__") or isinstance(val, (ModuleType, FunctionType, type)):
            continue
        res[nom] = val
    return res


def court(val, largeur=40):
    t = repr(val)
    return t if len(t) <= largeur else t[: largeur - 3] + "..."


def tracer(chemin):
    chemin = Path(chemin).resolve()
    source = chemin.read_text(encoding="utf-8")
    lignes = source.splitlines()
    code = compile(source, str(chemin), "exec")
    fichier = code.co_filename
    vraie_sortie = sys.stdout
    tampon = io.StringIO()  # ce que le programme affiche pendant une ligne

    etapes = [0]
    en_attente = {}  # frame -> (n° de ligne, variables avant la ligne)
    profondeur = {}  # frame -> profondeur d'appel (0 pour le programme principal)
    arret = [False]  # après un arrêt forcé, on n'affiche plus rien
    en_erreur = set()  # frames traversées par une erreur : pas de « renvoie »

    def decalage(frame):
        return "  " * min(profondeur.get(frame, 0), 20)  # au-delà de 20, on ne décale plus

    def terminer_ligne(frame):
        numero, avant = en_attente.pop(frame)
        apres = variables_visibles(frame)
        # Séance 4 : repérer les alias, deux noms pour le même objet modifiable (liste, dictionnaire, ensemble)
        deja_vus = {}
        f_ext = frame.f_back
        while f_ext is not None:  # noms des fonctions appelantes et du programme principal
            if f_ext.f_code.co_filename == fichier:
                for n_ext, v_ext in variables_visibles(f_ext).items():
                    if isinstance(v_ext, (list, dict, set)):
                        deja_vus.setdefault(id(v_ext), n_ext)
            f_ext = f_ext.f_back
        morceaux = []
        for nom, val in apres.items():
            change = nom not in avant or type(avant[nom]) is not type(val) or avant[nom] != val
            alias = ""
            if isinstance(val, (list, dict, set)):
                if id(val) in deja_vus:
                    alias = f" (même objet que {deja_vus[id(val)]})"
                else:
                    deja_vus[id(val)] = nom
            morceaux.append(f"{'*' if change else ' '}{nom} = {court(val)}{alias}")
        texte = lignes[numero - 1].strip() if 0 < numero <= len(lignes) else ""
        dans = "" if frame.f_code.co_name == "<module>" else f"[{frame.f_code.co_name}] "
        vraie_sortie.write(f"{decalage(frame)}│ ligne {numero:>3} │ {dans + texte:<46.46} │ {'  '.join(morceaux)}\n")
        affiche = tampon.getvalue()
        tampon.seek(0)
        tampon.truncate()
        for l in affiche.splitlines():
            vraie_sortie.write(f"{decalage(frame)}│           │ {'':<46} │   >>> affiche : {l}\n")

    def suivi(frame, evenement, arg):
        if frame.f_code.co_filename != fichier or arret[0]:
            return None
        if evenement == "call":
            if frame.f_code.co_name == "<module>":
                profondeur[frame] = 0
                return suivi
            profondeur[frame] = profondeur.get(frame.f_back, 0) + 1
            if profondeur[frame] > MAX_PROFONDEUR:
                arret[0] = True
                raise RecursionTropProfonde()
            noms = frame.f_code.co_varnames[: frame.f_code.co_argcount]
            params = ", ".join(f"{n}={court(frame.f_locals.get(n), 20)}" for n in noms)
            vraie_sortie.write(f"{decalage(frame)}→ appel {frame.f_code.co_name}({params})\n")
            return suivi
        if evenement in ("line", "return") and frame in en_attente:
            terminer_ligne(frame)
        if evenement == "exception":
            en_erreur.add(frame)
            return suivi
        if evenement == "return" and profondeur.get(frame, 0) > 0:
            if frame in en_erreur:
                del profondeur[frame]
                return suivi
            vraie_sortie.write(f"{decalage(frame)}← {frame.f_code.co_name} renvoie {court(arg)}\n")
            del profondeur[frame]
            return suivi
        if evenement == "line":
            etapes[0] += 1
            if etapes[0] > MAX_ETAPES:
                arret[0] = True
                if profondeur.get(frame, 0) >= 10:  # beaucoup d'appels imbriqués : c'est une récursion, pas un while
                    raise RecursionTropProfonde()
                raise BoucleInfinie()
            en_attente[frame] = (frame.f_lineno, dict(variables_visibles(frame)))
        return suivi

    print(f"Trace de {chemin.name}")
    print("Les variables sont montrées APRÈS l'exécution de chaque ligne ; * = vient de changer.")
    print("─" * 100)
    espace = {"__name__": "__main__", "__file__": str(chemin)}
    probleme = None
    sys.stdout = tampon
    sys.settrace(suivi)
    try:
        exec(code, espace)
    except RecursionTropProfonde:
        probleme = ("RÉCURSION TROP PROFONDE (trop d'appels imbriqués) : le cas de base est-il atteint ?\n"
                    "(Sans le traceur, Python s'arrêterait vers 1000 appels avec l'erreur RecursionError.)")
    except BoucleInfinie:
        probleme = (f"ARRÊT : plus de {MAX_ETAPES} lignes exécutées. Votre programme contient peut-être "
                    "une BOUCLE INFINIE\n(une condition de « while » qui ne devient jamais fausse).")
    except Exception as erreur:
        probleme = f"Le programme s'est arrêté sur une erreur : {type(erreur).__name__} : {erreur}"
    finally:
        sys.settrace(None)
        sys.stdout = vraie_sortie
    reste = tampon.getvalue()
    if reste:
        print(reste, end="")
    print("─" * 100)
    print(probleme or f"Fin du programme ({etapes[0]} lignes exécutées).")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Utilisation : python tracer.py chemin/vers/programme.py")
        print("Exemple     : python tracer.py traces/trace_3_pile.py")
        sys.exit(1)
    tracer(sys.argv[1])
