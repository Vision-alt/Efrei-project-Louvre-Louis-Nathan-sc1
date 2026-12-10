import json
from utils import *

def _lire_personnages(nom_fichier):
    path= chemin(nom_fichier)
    liste=[]
    with open(path, 'r', encoding='utf-8') as f:
        d=json.load(f)
    for personne in d:
        liste.append((personne['code'], personne['nom'], personne['role']))
    tuplelist=tuple(liste)
    return tuplelist

def link_name_with_code():
    path=chemin("employes.json")
    dico={}
    with open(path,'r', encoding='utf-8') as f:
        d=json.load(f)
    for clee in d:
        dico[clee['code']]= clee['nom']
    return dico


visiteurs=_lire_personnages("visiteurs.json")
employes=_lire_personnages("employes.json")
print (link_name_with_code())