import json
def enregistrer(url,resultat):
    fichier=open("data.json","r")
    donnees=json.load(fichier)
    fichier.close()
    element={"url":url,"resultat":resultat}
    donnees.append(element)
    fichier=open("data.json","w")
    json.dump(donnees,fichier,indent=4)
    fichier.close