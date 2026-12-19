
from utils import *
import os
def _charger_enigme(identifiant):
    enigme={}
    donne=chercher_fichier('enigmes.json')
    for obj in donne:
        if obj["id"]==identifiant:
            enigme=obj
            break
    return(enigme)



def _normaliser(texte):
    texte= texte.lower()
    texte=texte.strip()
    texte= texte.split()
    texte="_".join(texte)
    accents = {
    "à": "a",
    "â": "a",
    "ä": "a",
    "á": "a",
    "ã": "a",
    "å": "a",
    "é": "e",
    "è": "e",
    "ê": "e",
    "ë": "e",
    "í": "i",
    "ì": "i",
    "î": "i",
    "ï": "i",
    "ó": "o",
    "ò": "o",
    "ô": "o",
    "ö": "o",
    "õ": "o",
    "ú": "u",
    "ù": "u",
    "û": "u",
    "ü": "u",
    "ý": "y",
    "ÿ": "y",
    "ç": "c",
    "ñ": "n",
    "œ": "oe",
    "æ": "ae"
}
    for lettre in accents:
        texte=texte.replace(lettre,accents[lettre])

    return texte

def enigme_logique(detective):
    enigme=_charger_enigme("E01")
    print(enigme["question"])
    essai=3
    reussite=False
    while essai>0 and reussite==False:
        if input("entrez le code ") ==enigme["reponse"]:
            print("la porte s'ouvre")
            reussite=True
            detective["score"]+=10
            print(detective["score"])
        elif essai>1:
            print("mauvais code")
            essai-=1
        else:
            print("tanpis pour le code je force la porte au pied de biche")
            essai-=1
            detective["score"]-=10
            print(detective["score"])
    return reussite


def mots_cles(detective): 
    enigme=_charger_enigme("E02")
    print(enigme["texte"])
    essai=3
    reussite=False
    while essai>0 and reussite==False:
        if _normaliser(input("entrez mot qui se repete ")) ==_normaliser(enigme["reponse"]):
            print("bon mot")
            reussite=True
            detective["score"]+=10
            print(detective["score"])
        elif essai>1:
            print("mauvais mot")
            essai-=1
        else:
            print("le bon mot etait",enigme["reponse"])
            essai-=1
            detective["score"]-=10
            print(detective["score"])
    return reussite

def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    affairechoisis=[]
    for i in enigme["versions"]:
        if i["type"]==verite["type_affaire"]:
            affairechoisis=i
            break

    if affairechoisis!=[]:
        essai=3
        while essai >0:
            print(affairechoisis["question"])
            for lettres in affairechoisis["choix"]:
                print(lettres,i["choix"][lettres])
            reponse=input("réponse:")
            reponse=_normaliser(reponse)
            reponse=reponse.upper()
            if reponse in affairechoisis["choix"]:
                essai-=1
                if reponse==affairechoisis["bonne_reponse"]:
                    print("bonne réponse")
                    modifier_score(detective,10)
                    return True

                else:
                    print("mauvaise réponse")                    
                    modifier_score(detective,-3)
    print("La bonne réponse était :", affairechoisis["bonne_reponse"])
    return False
    


