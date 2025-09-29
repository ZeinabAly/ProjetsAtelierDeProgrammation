""" 
Exercice 4 - FizzBuzz 
Un exercice simple et récurrent dans de nombreux tests de recrutements. 
Ecrire une fonction qui itère sur les nombres de 1 à n, et qui pour chaque nombre i, écrit : 
• Fizz si le nombre est multiple de 3 ; 
• Buzz si le nombre est multiple de 4 ; 
• FizzBuzz si le nombre est à la fois multiple de 3 et de 4; 
• i si aucune des conditions n’est vérifiée. 

"""

def fizzbuzz(nombre: int)->None:
    """ 
        Prend un nbre et affiche fizz s'il est multiiple de 3,
        itère de i au nombre, 
        buzz s'il est multiple de 4
        fizzbuzz s'il est multiple des 2
    """
    for i in range(1, nombre + 1):
        if i % 3 == 0 and i % 4 == 0: 
            print(i, " FizzBuzz")
        elif i % 3 == 0: 
            print(i, " Fizz")
        elif i % 4 == 0: 
            print(i, " Buzz")
        else:
            print(i)

#PALYNDROME

def is_palyndrome(ma_chaine:str) -> bool:
    """ Prend une chaine de caractere
        Retourne True si la chaine est un palyndrome
        False sinon
    """
    chaine2 = ""
    i = len(list(ma_chaine)) - 1
    while i >= 0:
        chaine2 += ma_chaine[i]
        i -= 1
    
    # TESTER
    if ma_chaine.strip().lower() == chaine2.strip().lower():
        return True
    return False


if __name__ == "__main__":
    # Test simple
    fizzbuzz(20)
    mot = input("Entrez un mot pour tester s'il est un palyndrome : ")
    print(is_palyndrome(mot))

    if is_palyndrome(mot):
        print(f"{mot} est un palyndrome")
    else:
        print(f"{mot} n'est pas un palyndrome")