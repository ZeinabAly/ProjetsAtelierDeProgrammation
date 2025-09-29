""" 
Exercice 2 - Recherches, fonctions boolénnes, boucles while 
Définissez les fonctions suivantes : 
1) fonction position(lst,elt) qui admet en paramètres une liste lst d'entiers et un entier 
elt et retourne l'indice de l'entier elt dans la liste lst. Si l'entier elt n'est pas présent 
dans la liste, la fonction retourne la valeur -1. Vous supposerez que tous les entiers 
présents dans la liste ne peuvent apparaitre qu'une et une seule fois et que la liste 
n'est pas triée. 
a. Définissez une première version de la fonction en utilisant un parcours 
systématique (boucle for) 
"""

def position(ma_liste: list, elt: int) -> int:
    """ Prends une liste et un entier
        Retourne la position de l'entier dans la liste"""

    for i in ma_liste :
        if i == elt:
            return ma_liste.index(i)
    return -1 



""" 
b. Définissez une deuxième version de votre fonction en utilisant une boucle 
while qui s'arrête lorsque l'élément e est trouvé ou quand on arrive en fin de 
liste dans le cas où l'élément n'est pas présent. 
"""
def position2(ma_liste: list, elt: int) -> int:
    """ Prends une liste et un entier
        Retourne la position de l'entier dans la liste"""
    
    i = 0
    while i < len(ma_liste):
        if ma_liste[i] == elt:
            return i
        i += 1
    return -1 





"""
2) fonction nb_occurrences(lst,e) qui admet en paramètres une liste lst d'entiers et un 
entier e, et retourne le nombre d'occurrences de l'entier e dans la liste lst. On suppose 
que la liste lst peut comporter des répétitions.  
NB : pour tester votre fonction positionTri, vous pourrez utiliser la fonction sorted(L) 
qui renvoie une nouvelle liste correspondant à la liste L triée ou la méthode sort de la 
classe List qui effectue un tri sur la liste L elle-même (L.sort()). 
"""


def nb_occurrences(ma_liste : list , element : int) -> int:
    """ Retourne le nbre de fois qu'un element est repeté dans une liste
    utiliser l.sort() pour trier avant avant de commencer a chercher, cela prend moins de temps (complexité)
    """
    ma_liste = sorted(ma_liste)
    compteur = 0
    for i in range(len(ma_liste)):
        if ma_liste[i] == element:
            compteur += 1
    return compteur


# FONCTION PRINCIPALE POUR TESTER LES FONCTIONS
if __name__ == "__main__":
    """ Tests simples """
    liste_test = [2, 13, 6, 4, 13]
    element_test = 13

    print(f"{element_test} est repeté {nb_occurrences(liste_test, element_test)} fois dans la liste")
    print(f"{element_test} se trouve a l'indice {position(liste_test, element_test)} de la liste")
    print(f"{element_test} se trouve a l'indice {position2(liste_test, element_test)} de la liste")