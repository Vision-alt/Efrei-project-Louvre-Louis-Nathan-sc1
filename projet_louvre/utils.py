import os
import json


def chemin(nom): #fonction qui ajoute data/ a un mot
    nom="projet_louvre/data/"+nom
    return nom

def existefichier(nomfichier):
    return os.path.exists(chemin(nomfichier))

def estvide(nomfichier):
    with open(chemin(nomfichier), "r") as fichier:
        texte = fichier.read()

    if texte.strip() == "":
        return True


def charger_fichier(nom): # juste lis un fichier
    with open(chemin(nom),"r",encoding="utf-8") as file:
        content= json.load(file)
    return content

def ecrire_json(donnees, nom):#juste ecrit donne dans un json
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):# ajoute message au fichier journal enquete
    path=chemin("journal_enquete.txt")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(message, f, ensure_ascii=False, indent=4)

def remplacer_rapport(contenu):#remplace le fichier raport final par contenu
    path=chemin("rapport_final.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(contenu)


def trier(scores):#trie les codes en fonction du score et renvoi un tuple code score
    tuples = []
    tuples = list(scores.items())#tout mettre dans une liste en forme de tuple
    tuplestrie=[tuples[0]]
    for i in range(1,len(tuples)):
        for j in range(len(tuplestrie)):
            if tuples[i][1]>tuplestrie[j][1]:
                tuplestrie.insert(j,tuples[i])
                break
            elif j==len(tuplestrie)-1:
                tuplestrie.append(tuples[i])
                break
    return tuplestrie

def modifier_score(detective, points):
    detective["score"] += points