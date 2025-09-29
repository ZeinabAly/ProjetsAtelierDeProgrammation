""" EXERCICE 1: Generation des listes de nombres aléatoires """

from random import randint

#METHODE1
def gen_list_random_int1(int_nbr:int = 5, int_binf:int = 1, int_bsup:int =  7):
    """ Renvoie une liste de int_nbr entiers, compris entre int_binf et int_bsup """

    ma_liste  = []
    for _ in range(int_nbr):
        ma_liste .append(randint(int_binf, int_bsup))
    return ma_liste 

#METHODE2
def gen_list_random_int(int_nbr:int = 5, int_binf:int = 1, int_bsup:int =  7):
    return [randint(int_binf, int_bsup) for _ in range(int_nbr)]
    


print(gen_list_random_int())
print(gen_list_random_int(10, 4, 20))
