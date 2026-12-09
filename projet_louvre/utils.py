import os
import json


def chemin(nom): #fonction immonde qui ajoute data/ a un mot
    nom="data/"+nom
    return nom

def charcher_fichier(nom): # juste lis un fichier
    with open(chemin(nom),"r",encoding="utf-8") as file:
        content= json.load(file)
    return content

def ecrire_json(donnees, nom):#juste ecrit donne dans un json
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):# ajoute message au fichier journal enquete
    with open("data/journal_enquete.txt", "w", encoding="utf-8") as f:
        json.dump(message, f, ensure_ascii=False, indent=4)

def remplacer_rapport(contenu):#remplace le fichier raport final par contenu
    with open("data/rapport_final.tx", "w", encoding="utf-8") as f:
        f.write(contenu)


# def trier(scores):#trie les codes en fonction du score et renvoi un tuple code score
#     tuples= list(scores.items())#tout mettre dans une liste en forme de tuple
#     tuplestrie=[tuples[0]]
#     for i in range(1,len(tuples)):
#         if tuples[i][1]<tuplestrie[0][1]:#test si le score du tuple i est 
#             tuplestrie.insert(0,tuples[i])
#         else:
#             for j in range (1,len(tuplestrie)):
#                 if tuples[i]>
#                 tuplestrie.append(tuples[i])

#     print(tuplestrie)

# scores = {"A01": 15, "A02": 19, "A03": 18, "A04": 12}
# trier(scores)