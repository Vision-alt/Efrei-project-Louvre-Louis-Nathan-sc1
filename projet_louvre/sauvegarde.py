from utils import *
import time
def verifier():
    save="sauvegarde.json"
    cles = ["detective", "contexte", "verite"]
    if not existefichier(save):
        return False

    if estvide(save):
        return False

    contenu=charger_fichier(save)

    for i in cles:
        if i in contenu:
            if contenu[i]==None:
                return False
        if i not in contenu:
            return False    
                
    return True

def charger():
    if verifier():
        contenu = charger_fichier("sauvegarde.json")
        detective = contenu["detective"]
        contexte = contenu["contexte"]
        verite = contenu["verite"]
        return detective, contexte, verite
    else:
        return None, None, None

def sauvegarder(detective, contexte, verite):

    sauvegarde = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": None
    }

    if detective != None or contexte != None or verite != None:
        sauvegarde["sauvegarde_le"] = time.strftime("%d/%m/%Y %H:%M:%S")
        print("Sauvegardé à", sauvegarde["sauvegarde_le"])

    ecrire_json(sauvegarde, "sauvegarde.json")

def effacer():
    sauvegarder(None,None,None)
    print("sauvegarde réinitialisée")

