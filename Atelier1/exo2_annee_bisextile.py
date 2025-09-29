#PROUVER QU'UNE ANNEE EST BISEXTILE


""" 
    EXO2 : ECRIRE UNE FONCTION QUI PERMET DE DETERMINER SI UNE ANNEE EST BISEXTILE OU PAS
"""

def est_bisextile(annee: int) -> bool: 
    """ Retourne True si l'année est bisextile, False sinon """
    if (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0):
        return True
    else:
        return False




def demander_annee()->int:

    """ La fonction qui permet de demander l'année"""
    annee = input("Donnez une année : ")
    while not annee.isdigit(): 
        annee = input("Veuillez donner un nombre : ")

    return int(annee)
    


# LA FONCTION MAIN
if __name__ == "__main__":

    annee = demander_annee()   
    annee_is_bisextile = est_bisextile(annee)

    if(annee_is_bisextile):
        print(f"L'année {annee} est bisextile")
    else:
        print(f"L'année {annee} n'est pas bisextile")

