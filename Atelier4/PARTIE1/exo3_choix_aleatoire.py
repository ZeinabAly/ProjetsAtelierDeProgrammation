from random import randint

""" EXERCICE 3 - Choix aléatoire d'un élément dans une liste """


def choose_element_list(list_in_which_to_choose:list):
    """
    Retourne un élément choisi aléatoirement dans la liste sans la modifier.
    """
    if not list_in_which_to_choose:  # sécurité si la liste est vide
        raise ValueError("La liste ne peut pas être vide.")
    return list_in_which_to_choose[randint(0, len(list_in_which_to_choose) - 1)]


ma_liste = [1, 2, 3, 4, 5]
print(choose_element_list(ma_liste))