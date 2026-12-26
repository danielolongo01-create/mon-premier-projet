import requests

try: 
    reponse= requests.get("https://api.github.com")
    print(reponse.status_code)
except requests.exceptions.ConnectionError:
    print("impossible de joindre le site. vérifie ta connexion ")