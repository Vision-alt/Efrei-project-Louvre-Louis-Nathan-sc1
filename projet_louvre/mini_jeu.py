
from utils import *
import os
def _charger_enigme(identifiant):
    enigme={}
    donne=chercher_fichier('enigmes.json')
    for obj in donne:
        if obj["id"]==identifiant:
            enigme[0]=obj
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

print(_normaliser("j'aime mangèr Deês Pçieds"))
    