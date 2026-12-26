def evaluer (nom, niveau, seuil=5):
    if niveau < seuil:
        return f"{nom}: à renforcer"
    return f"{nom}: ok"

def compter_a_renforcer (niveaux, seuil=5):
    """Renvoie le nombre de compétences dont le niveau est sous le seuil."""
    compteur= 0
    for niveau in niveaux.values():
        if niveau < seuil:
            compteur+=1
    return compteur
