import json
from utils import *

def _lire_personnages(nom_fichier):
    liste=[]
    d=chercher_fichier(nom_fichier)
    for personne in d:
        liste.append((personne['code'], personne['nom'], personne['role']))
    tuplelist=tuple(liste)
    return tuplelist

def link_name_with_code():
    dico={}
    d=chercher_fichier("employes.json")
    for clee in d:
        dico[clee['code']]= clee['nom']
    return dico


VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")
print (link_name_with_code())