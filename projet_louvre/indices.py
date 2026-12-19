from utils import *
from personnages import *

def choisir_indices(type_affaire):
    L=[]
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
        return L
        
    if type_affaire != "faux_vol":
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
        return L
        
    if type_affaire == "mise_en_scene":
        L.append("I08")
        return L
    

def _cibles(role, verite):
    implique = []
    innocente = []
    cible = None
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piege = verite["innocente"]
    
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice is not None:
            cible = complice
        else:
            cible = coupable
    elif role == "empreinte_gants" or role == "chronologie_trou":
        cible = coupable
    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            cible = piege
        else:
            cible = coupable
    elif role == "mise_en_scene":
        cible = piege
    elif role == "alibi_solide":
        for code, nom, fonction in VISITEURS:
            if code != coupable and code != piege:
                innocente.append(code)
    elif role == "faux_vol":
        for code, nom, fonction in VISITEURS:
            innocente.append(code)
    if cible is not None:
        implique.append(cible)
    return implique, innocente


def cartes_trouvees(detective, verite):
    indices = charger_fichier("indices.json")


verite = {
    "coupable_principal": "V04",
    "complice": "E02",
    "type_affaire": "voleur_complice",
    "innocente": None
}

print(_cibles("contournement_alarme", verite))
print(_cibles("empreinte_gants", verite))
print(_cibles("alibi_solide", verite))