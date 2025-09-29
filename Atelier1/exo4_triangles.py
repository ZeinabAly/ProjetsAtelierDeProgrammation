def forme_triangle(a: int, b: int, c: int)-> bool:
    """ Verifier et retourne true si 3 segments forment un triangles, False sinon """
    
    return a < (b + c) and b < (a + c) and c < (a + b)
    

    
def demander_segment(nom: str) -> int:
    """ Demande un segment à l'utilisateur et vérifie la saisie """

    valeur = input(f"Entrez le segment {nom} : ")
    while not (valeur.isdigit() and int(valeur) > 0):
        valeur = input(f"Veuillez taper un nombre positif pour le segment {nom} : ")
    return int(valeur)



if __name__ == "__main__":
    """ Programme principal """

    print("Entrez les dimensions des 3 segments :")

    a = demander_segment("a")
    b = demander_segment("b")
    c = demander_segment("c")

    if(forme_triangle(a, b, c)):
        print("Les segments forment un triangle")
    else:
        print("Les segments ne forment pas un triangle")