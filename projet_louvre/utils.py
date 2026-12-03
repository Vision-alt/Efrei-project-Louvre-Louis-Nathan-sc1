import os
import json


def chemin(nom): #fonction immonde qui ajoute data/ a un mot
    nom="data/"+nom
    return nom

def charcher_fichier(nom): # juste lis un fichier
    with open(chemin(nom),"r",encoding="utf-8") as file:
        content= json.load(file)
    return content

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open("data/journal_enquete.txt", "w", encoding="utf-8") as f:
        json.dump(message, f, ensure_ascii=False, indent=4)

def remplacer_rapport(contenu):
    with open("data/rapport_final.tx", "w", encoding="utf-8") as f:
        f.write(contenu)
