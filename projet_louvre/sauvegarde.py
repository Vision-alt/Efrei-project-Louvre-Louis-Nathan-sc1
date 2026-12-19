from utils import *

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

print(verifier())