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
    

def cibles(role,verite):
#voila ca c'est une fonction qui cibles
    implique = []
    innocente = []
    
    if verite["complice"] != None:
         implique.append(verite["complice"])
    else:
        implique.append(verite["coupable_principal"])
        return implique, innocente
    
    if role == "empreinte_gants" or role == "chronologie_trou" :
        implique.append(verite["coupable_principal"])
    elif role == "extrait_camera":
        implique.append(verite["complice"])
    elif role == "mise_en_scene":
        innocente.append(verite["complice"])
    elif role == "faux_vol":
        innocente.append(verite["complice"])
    else:
        return implique, innocente
    





verite = {
"coupable_principal": "V04",
"complice": "E02",
"type_affaire": "voleur_complice",
"innocente": None,
"vol_au_depart": 20600000,
"scores_de_base": {"V01": 18, "V02": 7, "V03": 25, "V04": 12,
                   "V05": 21, "V06": 9, "V07": 28, "E01": 15,
                   "E02": 23, "E03": 8, "E04": 19, "E05": 11
} }