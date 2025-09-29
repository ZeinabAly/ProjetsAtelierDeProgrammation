""" 
Exercice 5 - Rendu de monnaie 
Ecrire une fonction, qui prend en paramètre une somme d’argent à rendre, et une collection 
(par exemple une liste) indiquant le nombre de pièces et billets à disposition, et retourne le 
nombre de pièces/billets de chaque valeur à rendre.
"""


""" 
Principe :
On commence par parcourir les pieces disponibles de la plus grande à la plus petite.
A chaque tour, si le billet/ pièce est inferieur ou egal a la monnaie a rendre, on conserve la valeur dans un tableau 
et on soustrait cette valeur a la monnaie a rendre.
Ainsi de suite jusqu'a ce que la monnaie a rendre soit nulle.
"""
 

def rendu_monnaie(monnaie_a_rendre: float, pieces_disponibles: tuple) -> list:
    """ 
        Prend un montant a rendre et une liste de billets et pieces disponibles 
        et retourne la liste des billets et pieces a rendre
    """
    rendu = []
    reste = round(monnaie_a_rendre, 2)
    for valeur in pieces_disponibles:
        while reste >= valeur:
            rendu.append(valeur)
            reste = round(reste - valeur, 2)
    return reste, rendu
        


if __name__ == "__main__":
    # Test simple
    
    pieces_disponibles = (
        500, 200, 100, 50, 20, 10, 5,
        0.5, 0.2, 0.1, 0.02, 0.01
    )

    print(rendu_monnaie(100, pieces_disponibles))
    print(rendu_monnaie(88.37, pieces_disponibles))