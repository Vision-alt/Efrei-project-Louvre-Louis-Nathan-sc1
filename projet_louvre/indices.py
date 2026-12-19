from utils import charger_fichier, trier
from personnages import VISITEURS, CODES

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


def cartes_trouvees(detective, verite):
    indices = charger_fichier("indices.json")
