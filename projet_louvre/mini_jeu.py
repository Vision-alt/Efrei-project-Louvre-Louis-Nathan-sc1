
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


    