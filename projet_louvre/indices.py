from utils import *
from personnages import *

def choisir_indices(type_affaire):
    L=[]
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
    else:
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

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
    cartes_enrichies = []
    indices = charger_fichier("indices.json")
    for code in detective["indices_trouves"]:
        for indice in indices:
            if indice["id"] == code:
                implique, innocente = _cibles(indice["role"], verite)
                carte = {
                    "id": indice["id"],
                    "titre": indice["titre"],
                    "texte": indice["texte"],
                    "role": indice["role"],
                    "implique": implique,
                    "innocente": innocente
                }
                cartes_enrichies.append(carte)
    return cartes_enrichies

def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"]:
        scores[code] = verite["scores_de_base"][code]
    for carte in cartes_trouvees(detective, verite):
        for code in carte["implique"]:
            scores[code] += 15
        for code in carte["innocente"]:
            scores[code] -= 20
    hypotheses = []
    for code in scores:
        if scores[code] > 100:
                    scores[code] = 100
        if scores[code] < 0:
                    scores[code] = 0
        if scores[code] >= 70:
                    hypotheses.append(CODES[code] + " : très suspect.")
        elif scores[code] >= 45:
                    hypotheses.append(CODES[code] + " : suspect.")
        elif scores[code] <= 10:
              hypotheses.append(CODES[code] + " : quasiment innocenté.")
    detective["hypotheses"] = hypotheses
    return scores

def afficher_cartes(detective, verite):
    for carte in cartes_trouvees(detective, verite):
        print("Carte découverte :", carte["titre"], carte["texte"])


def afficher_scores(scores):
    print("Scores de suspicion :")
    for code, score in trier(scores):
        print(CODES[code], ":", score, "/ 100")