import time

def titre():
    print(" vous incarne un détective chargé d'enquêter sur la disparition de quatre bijoux dans la Galerie d'Apollon du musée du Louvre. ")


def main():    
    detective = {
    "nom": "",
    "chapitre": 1,
    "score": 0,
    "suspects_identifies": [""],
    "indices_trouves": [""]
    }
    nom=""
    while nom =="":
        nom=input("entre ton nom: ")
    
    detective.update({"nom":nom})
    print("chargement des donnés")
    time.sleep(0.7)
    print("fin du chargement")
    print(f"bonjour detective {nom}")
    return detective


titre()
main()