import requests


def analyser_url(url):

    adresse = "https://urlhaus-api.abuse.ch/v1/url/"

    donnees = {"url": url}

    try:

        reponse = requests.post(adresse, data=donnees, timeout=15)

        resultat = reponse.json()

        if resultat["query_status"] == "ok":
            return "Lien malveillant signale"

        elif resultat["query_status"] == "no_results":
            return "Aucune menace trouvee dans URLhaus"

        else:
            return "Resultat inconnu"

    except:
        return "Erreur de connexion"
