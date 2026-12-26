from outils import evaluer, compter_a_renforcer

niveaux = {"python" : 3, "html" : 5, "sql" : 2}

for nom, niveau in niveaux.items():
    resultat = evaluer(nom, niveau)
    print(resultat)
nombre= compter_a_renforcer(niveaux)
print(f"nombre de compétences à renforcer: {nombre}")