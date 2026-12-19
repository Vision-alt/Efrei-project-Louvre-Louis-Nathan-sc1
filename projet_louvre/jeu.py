import random
from personnages import VISITEURS, EMPLOYES, CODES
from utils import *
from indices import *
from mini_jeu import *
from enquete import *
from sauvegarde import *

def entrer():
    print("Bonjour cher enquetrice et enqueteur !")
    input("Appuyez sur Entrée pour commencer l'enquête...")


def _generer_partie():
    type_affaire = random.choice(("voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"))
    coupable = None
    complice = None
    innocente = None
    if type_affaire != "faux_vol":
        coupable = random.choice(VISITEURS)
        if type_affaire == "voleur_complice":
            L = []
            for i in VISITEURS:
                L.append(i)
            complice = random.choice(L)
    else:
        coupable_principale = None