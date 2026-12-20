import json

def evaluer(nom, niveau, seuil=5):
    if niveau < seuil:
        return f"{nom}: à renforcer"
    else:
        return f"{nom}: ok"
def compter_a_renfoercer (niveaux, seuil=5):
    compteur = 0
    for niveau in niveaux.values():
        if niveau < seuil:
            compteur += 1

with open ("niveaux.json", "w", encoding="utf-8") as f: