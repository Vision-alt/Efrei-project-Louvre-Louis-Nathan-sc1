import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier


def trouver_personne(code):
    for identifiant, nom, role in VISITEURS:
        if identifiant == code:
            return "visiteur", nom, role
    for identifiant, nom, role in EMPLOYES:
        if identifiant == code:
            return "employe", nom, role
    return None, None, None

import random
from personnages import VISITEURS, EMPLOYES
from utils import charger_fichier


def trouver_personne(code):
    for identifiant, nom, role in VISITEURS:
        if identifiant == code:
            return "visiteur", nom, role
    for identifiant, nom, role in EMPLOYES:
        if identifiant == code:
            return "employe", nom, role
    return None, None, None


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)
    if categorie is None:
        print("Personnage inconnu.")
        return
    implique = code == verite["coupable_principal"] or code == verite["complice"]
    branche = "innocent"
    if implique:
        branche = "coupable"
    for fiche in charger_fichier("temoignages.json"):
        if fiche["code"] == code:
            temoignage = random.choice(fiche[branche])
            nerveux = implique
            if random.randint(1, 10) <= 3:
                nerveux = not nerveux
            print("Vous interrogez", nom + ",", role + ".")
            print(nom, "déclare : «", temoignage, "»")
            if nerveux:
                print("Micro-attitude : le témoin paraît nerveux.")
            else:
                print("Micro-attitude : le témoin paraît calme.")
            if code not in contexte["interroges"]:
                contexte["interroges"].append(code)
                detective["score"] += 5
            if categorie == "visiteur" and code not in detective["suspects_identifies"]:
                detective["suspects_identifies"].append(code)
            return
