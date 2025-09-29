""" 
Exercice 1 -Algorithmes classiques 

"""

"""I- 1) fonction moyenne_dune_lst(ma_liste : list)-> float: qui admet 
en paramètre une liste d'entiers ma_liste et renvoie la moyenne des valeurs de la 
liste. La fonction doit renvoyer 0 si la liste est vide. """

def moyenne_dune_lst(ma_liste : list)-> float:
    """Prend une liste en parametre 
    et renvoie la moyenne des elements
    """
    if ma_liste == []:
        return 0
    else:
        sum = 0
        for i in ma_liste: 
            sum += i
        return sum / len(ma_liste)


""" II- 2) fonction nb_sup (ma_liste : list , element : int) -> list 
qui admet en paramètre une liste d'entiers ma_liste et un element et 
retourne le nombre de valeurs strictement supérieures à element 
"""

#version avec une boucle for basée sur les indices (for i in range(.....)) 
def nb_sup1(ma_liste : list , element : int) -> int:
    """ Retourne le nbre d'elements sup a element """
    compteur = 0
    for i in range(len(ma_liste)):
        if ma_liste[i] > element:
            compteur += 1
    return compteur


#version avec une boucle for basée sur les éléments (for e in liste) 
def nb_sup2(ma_liste : list , element : int) -> list:
    """ etourne le nbre d'elements sup a element"""
    compteur = 0
    for i in ma_liste:
        if i > element:
            compteur += 1

    return compteur


#version avec une boucle while 
def nb_sup3(ma_liste : list , element : int) -> list:
    """ Retourne le nbre d'elements sup a element"""
    i = compteur = 0
    while i < len(ma_liste):
        if ma_liste[i] > element:
            compteur += 1
        i += 1
    return compteur



""" III- 
    3) fonction moy_sup (ma_liste : list,elt : int) -> float : qui 
    admet en paramètre une liste d'entiers ma_liste et un entier elt, et retourne la 
    moyenne des valeurs de la liste strictement supérieures à elt.
 """

def moy_sup (ma_liste : list,elt : int) -> float:
    """Retourne la moyenne des valeurs > a l'element donné"""
    if ma_liste == []:
        return 0
    else:
        # CREER UNE NOUVELLE LIST AVEC LES VALEURS TRIEES
        nouvelle_list = []
        for i in ma_liste:
            if i > elt:
                nouvelle_list.append(i)

        sum_sup = 0
        for i in nouvelle_list:
            sum_sup += i 

        #CALCUL DE LA MOYENNE
        if nouvelle_list == []:
            return 0
        else:
            return sum_sup / len(nouvelle_list)




""" IV- 
    4) fonction val_max(lst : list) -> float :  qui prend en paramètre une 
    liste d'entiers et retourne la valeur maximale de cette liste. 
 """ 

def val_max(lst : list) -> float:
    """ Retourne la valeur maximale de la liste"""
    valeur_max = lst[0]
    for i in lst:
        if i > valeur_max:
            valeur_max = i 
    return valeur_max

""" V-
 5) fonction ind_max(lst) -> int :  qui prend en paramètre une liste d'entiers 
et retourne l'indice de l'élément maximal de cette liste. La liste est supposée sans 
répétition. 
 """ 

def ind_max(lst) -> int:
    valeur = val_max(lst)
    return lst.index(valeur)


""" 
Remarques:  
• vos fonctions ne doivent rien afficher mais retourner un résultat. 
• vous prendrez soin d'éviter les répétitions de code entre vos fonctions 
• vous favoriserez la lisibilité du code 
• mettez les docstrings et les annotations de type 
• Réaliser une fonction de tests qui automatise les tests.  
"""


if __name__ == "__main__":
    """ Tests des fonctions """

    liste_test  = [1, 3, 4, 9, 21]

    print(f"La moyenne de la liste est : {moyenne_dune_lst(liste_test)}")
    print(f"Le nombre de valeur strictement sup a 3 est : {nb_sup1(liste_test, 3)}")
    print(f"Le nombre de valeur strictement sup a 3 est : {nb_sup2(liste_test, 3)}")
    print(f"Le nombre de valeur strictement sup a 3 est : {nb_sup3(liste_test, 3)}")
    print(f"La moyenne des valeurs strictement sup a elt est : {moy_sup(liste_test, 3)} ")
    print(f"La valeur max est : {val_max(liste_test)}")
    print(f"La valeur max de la liste se trouve a l'indexe : ", ind_max(liste_test))
        
