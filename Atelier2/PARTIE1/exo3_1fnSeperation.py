""" 
lst étant supposée non triée, on désire classer les nombres de la liste lst dans une 
deuxième liste lsep de même dimension en plaçant ensemble les nombres négatifs (sans 
les classer entre eux), ensemble les nombres nuls et ensemble les nombres positifs (sans 
les classer entre eux). La liste lsep sera remplie au fur et à mesure du parcours de lst, en 
plaçant les nombres négatifs à gauche en partant de la première case et les nombres 
positifs à droite en partant de la dernière case. Les cases comportant des zéros seront 
situées entre les nombres négatifs et les nombres positifs.
"""


def separer(lst: list) -> list:
    "Ajouter dans une 2e list,"
    " les nombres negatifs a gauche, "
    "positifs a droite et nuls au cnetrer"

    zero = 0
    lsep = [zero]
    indexZero = lsep.index(zero)

    for i in lst:
        if i < 0:
            lsep.insert(0, i)
        elif i > 0:
            lsep.append(i)
        else:
            lsep.insert(indexZero + 1, i)
    lsep.pop(indexZero)
    return lsep



#### 2e METHODE



def separer1(lst: list) -> list:
    """
    Sépare une liste en 3 groupes : négatifs, zéros, positifs
    sans trier à l'intérieur de chaque groupe
    """
    negatifs = []
    zeros = []
    positifs = []
    
    # Parcourir et séparer
    for nombre in lst:
        if nombre < 0:
            negatifs.append(nombre)
        elif nombre == 0:
            zeros.append(nombre)
        else:  # nombre > 0
            positifs.append(nombre)
    
    # Construire lsep : négatifs + zéros + positifs
    lsep = negatifs + zeros + positifs
    return lsep


if __name__ == "__main__":
    # Tests simples
    liste_test = [7, 4, -1, 0, 10, 5, -2, 0, 0]
    print("Liste originale :", liste_test)
    print("Liste séparée :", separer(liste_test))
    print("Liste séparée (méthode 2) :", separer1(liste_test))