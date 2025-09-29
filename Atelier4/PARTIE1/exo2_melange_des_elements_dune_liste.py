import random
""" EXERCICE 2 - Mélange des éléments d’une liste """

def mix_list(list_to_mix:list) ->list:
    """ Retourne une  liste mélangée de meme taille que la liste de depart """
    copie_list = list_to_mix[:]   # copie de la liste d'origine
    mixed_list = []
    for _ in range(len(list_to_mix)):
        element = random.choice(copie_list)
        mixed_list.append(element)
        copie_list.remove(element)
    return mixed_list




ma_liste = [1, 2, 3, 4, 5]
print("La liste de départ est : ", ma_liste)
print("Liste mélangée obtenue :", mix_list(ma_liste))
print("La liste de départ après melange : ", ma_liste)