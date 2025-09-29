import math

def calcul_distance(xa: int, xb:int, ya: int, yb:int, za: int, zb:int)-> float:
    """ Calcul et retourne la distance entre deux points en 3D"""
    #CALCUL DES CARRE

    return math.sqrt(pow((xb - xa), 2) + pow((yb - ya), 2)  + pow((zb - za), 2) )



def demander_coordonne(nom: str) -> int:
    """ Demande une coordonnée à l'utilisateur et vérifie la saisie """
    valeur = input(f"Entrez la coordonnée {nom} : ")
    while not valeur.lstrip('-').isdigit():
        valeur = input(f"Une valeur numerique pour {nom} : ")
    return int(valeur)



if __name__ == "__main__":

    """ Programme principal """
    print("Entrez les coordonnées du point A :")
    xa = demander_coordonne("xa")
    ya = demander_coordonne("ya")  
    za = demander_coordonne("za")

    print("Entrez les coordonnées du point B :")
    xb = demander_coordonne("xb")   
    yb = demander_coordonne("yb")
    zb = demander_coordonne("zb") 

    distance = calcul_distance(xa, xb, ya, yb, za, zb)

    print(f"La distance entre les deux points A et B est : {distance}")