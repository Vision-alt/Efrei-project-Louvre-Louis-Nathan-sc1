import json
from utils import *
import os
def _charger_enigme(identifiant):
    path=chemin('enigmes.json')
    enigme={}
    with open(path,'r',encoding='utf-8') as f:
        donne=json.load(f)
    for obj in donne:
        if obj["id"]==identifiant:
            enigme[0]=obj
            break
    return(enigme)

print(_charger_enigme('E03'))
    