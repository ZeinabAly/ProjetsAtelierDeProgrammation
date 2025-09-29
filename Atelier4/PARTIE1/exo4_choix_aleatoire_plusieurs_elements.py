""" EXERCICE 4 - Choix aléatoire de plusieurs éléments dans une liste """

from random import randint

def extract_elements_list(list_in_which_to_choose: list, int_nbr_of_element_to_extract: int):
    """Retourne une liste composée de n éléments choisis au hasard SANS répéter d'éléments."""
    if int_nbr_of_element_to_extract > len(list_in_which_to_choose):
        return "Impossible d'extraire plus d'éléments que la taille de la liste."
    
    copy_list = list_in_which_to_choose[:]  # copie pour préserver l'original
    extracted = []
    
    for _ in range(int_nbr_of_element_to_extract):
        index = randint(0, len(copy_list) - 1)
        extracted.append(copy_list.pop(index))  # retire de la copie et ajoute à la sous-liste
    
    return extracted




lst_sorted = [1, 2, 3, 4, 5]
print("Liste de départ :", lst_sorted)
sublist = extract_elements_list(lst_sorted, 3)
print("Sous-liste extraite :", sublist)
print("Liste de départ après appel :", lst_sorted)


# NB: 
# ma_liste = [1, 2, 3, 4, 5]
# print(random.sample(ma_liste, 3))  # Exemple de sortie : [2, 5, 1]
