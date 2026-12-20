import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import *
from indices import *
from mini_jeu import *
from enquete import *
from sauvegarde import *

def entrer():
    print("chapitre terminé")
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
    ecrire_json(verite, "verite_partie.json")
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

def _chapitre2(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("=" * 60)
    time.sleep(1.5)

    print("La scène est bouclée, rubalises déployées.")
    time.sleep(1.5)
    print("Les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes.")
    time.sleep(1.5)
    print("Le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")
    time.sleep(1.5)
    _relever_indice(detective, "I01", verite)
    time.sleep(1.5)
    enigme_logique(detective)
    time.sleep(1.5)
    print("Vous accédez aux enregistrements des caméras de surveillance.")
    noter_au_journal("Inspection de la scène du crime et accès aux caméras.")
    time.sleep(1.5)
    entrer()
    detective["chapitre"] = 3

def _chapitre3(detective, contexte, verite):
    print("=" * 60)
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("=" * 60)
    time.sleep(1.5)
    print("7 visiteurs étaient au musée pendant la nuit :")
    time.sleep(1.5)
    for i in VISITEURS:
        print(i[0]," - ",i[1],"(",i[2],")")

    print("")
    time.sleep(3)

    print("Cinq employés étaient de service :")
    time.sleep(1.5)
    for i in EMPLOYES:
        print(i[0]," - ",i[1],"(",i[2],")")
    print("")

    time.sleep(1.5)
    print("Interrogez les personnes une à une.")
    print("Tapez un code, 'aide' pour rappeler la liste ou 'suite' pour continuer.")

    continuer = True
    while continuer:
        code = input("Code : ").strip().upper()

        if code == "SUITE":
            continuer = False

        elif code == "AIDE":
            for i in CODES:
                print(i, "—", CODES[i])

        elif code in CODES:
            interroger(detective, code, verite, contexte)

        else:
            print("Code invalide.")

    print("Avant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")
    time.sleep(1.5)
    _relever_indice(detective, "I03", verite)

    if mots_cles(detective):
        print("Exact. Ce détail confirme plusieurs présences")
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre reste inexploitable.")

    print("En recoupant les déclarations, vous repérez une contradiction nette.")
    _relever_indice(detective, "I05", verite)

    noter_au_journal("Interrogatoires terminés et registre de présence examiné.")

    entrer()
    detective["chapitre"] = 4

def debuter_enquete(detective):
    reprise = False

    if verifier():
        choix = input("Voulez-vous reprendre votre sauvegarde ? (o/n) : ").strip().lower()

        while choix != "o" and choix != "n":
            choix = input("Veuillez saisir o ou n : ").strip().lower()

        if choix == "o":
            detective, contexte, verite = charger()
            reprise = True
            _afficher_etat(detective, verite)

    if not reprise :
        verite = _generer_partie()
        contexte = {"interroges": []}
        detective["chapitre"] = 1

    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    # if detective["chapitre"] == 4:
    #     _chapitre4(detective, contexte, verite)
    #     sauvegarder(detective, contexte, verite)

    # if detective["chapitre"] == 5:
    #     _chapitre5(detective, contexte, verite)
    #     sauvegarder(detective, contexte, verite)

    # if detective["chapitre"] == 6:
    #     _chapitre6(detective, contexte, verite)
    #     effacer()
