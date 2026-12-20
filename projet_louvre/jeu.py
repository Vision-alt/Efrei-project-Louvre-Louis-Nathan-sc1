import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import *
from indices import *
from mini_jeu import *
from enquete import *
from sauvegarde import *

def entrer():
    print("Bonjour chère enquêtrice et cher enquêteur !")
    input("Appuyez sur Entrée pour continuer l'enquête...")


def _generer_partie():
    type_affaire = random.choice(("voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"))
    coupable = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)[0]
    if type_affaire == "voleur_complice":
        complice = random.choice(EMPLOYES)[0]
    if type_affaire == "mise_en_scene":
        possibilites = []
        for code, nom, role in VISITEURS:
            if code != coupable:
                possibilites.append(code)
        innocente = random.choice(possibilites)
    valeur = 0
    for objet in charger_fichier("objets_voles.json"):
        valeur += objet["valeur_estimee"]
    scores = {}
    for code in CODES:
        scores[code] = random.randint(5, 30)
    verite = {
        "coupable_principal": coupable,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": valeur,
        "scores_de_base": scores
    }
    ecrire_json("verite_partie.json", verite)
    return verite


def _afficher_etat(detective, verite):
    print("Vous en êtes au Chapitre", detective["chapitre"])
    print("votre score est de :", detective["score"])
    noms = []
    for code in detective["suspects_identifies"]:
        noms.append(CODES[code])
    print("Suspects identifiés (" + str(len(noms)) + "/" + str(len(VISITEURS)) + ") :", ", ".join(noms))
    codes = detective["indices_trouves"]
    print("Indices trouvés (" + str(len(codes)) + ") :", ", ".join(codes))

def _relever_indice(detective, code, verite):
    if code in choisir_indices(verite["type_affaire"]) and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print("[+ Indice", code, "ajouté à votre dossier]")
        noter_au_journal("Indice découvert : " + code)

def _chapitre1(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("=" * 60)
    objets = charger_fichier("objets_voles.json")
    time.sleep(1.5)
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.\n")
    time.sleep(1.5)
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.\n"\
    "« Détective Warne, il faut venir immédiatement !\n" \
    " Cette nuit, la Galeried'Apollon a été dérobée.\n" \
    " Quatre pièces majeures ont disparu ")
    print("Liste des pièces disparues :")
    time.sleep(3)
    total=0
    for i in objets:
        print(i["id"], "—", i["nom"], "—", i["vitrine"],
          i["emplacement"], "—", i["valeur_estimee"], "€")

        total += i["valeur_estimee"]
    time.sleep(3)
    print("Valeur totale estimée :", total, "€")
    time.sleep(1.5)
    noter_au_journal("Découverte du vol des quatre bijoux de la Galerie d'Apollon.")
    entrer()
    detective["chapitre"] = 2

