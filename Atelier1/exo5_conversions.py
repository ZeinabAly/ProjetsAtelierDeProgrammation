# Exercice 5 - Conversion d’unités 
""" Ecrire une fonction qui réalise une conversion d’unité de masse, en prenant en entrée la valeur 
et l’unité de départ ainsi que l’unité d’arrivée, et retourne la valeur convertie. 
Exemple : conversion_masse(45, “kg”, “g”) devra retourner 45000. 
On ne sera pas obligé de représenter les unités sous forme de chaîne de caractères.
"""

VALEURSCONVERTIESGR= {
    'kg': 1000,
    'mg': 0.001, 'dag': 10,
    'cg': 0.01, 'hg': 100,
    'dg': 0.1, 'q': 100000, #quintal
    'g': 1, 't': 1000000
}



def conversion_masse(valeur: float, unite_depart: str, unite_arrivee: str) -> float:
    """ Convertit une valeur de masse d'une unité a une autre"""

    if unite_depart not in VALEURSCONVERTIESGR or unite_arrivee not in VALEURSCONVERTIESGR:
        raise ValueError("Unité non reconnue. Utilisez une des unités suivantes : " + ", ".join(VALEURSCONVERTIESGR.keys()))
    valeur_en_grammes = valeur * VALEURSCONVERTIESGR[unite_depart]
    valeur_convertie = valeur_en_grammes / VALEURSCONVERTIESGR[unite_arrivee]
    return valeur_convertie


def demander_valeur_a_convertir() ->float:
    """ Demande une valeur à l'utilisateur et verifie la saisie """

    while True:
        try:
            return float(input("Entrez la valeur à convertir : "))
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre !")


if __name__ == "__main__":
    valeur = demander_valeur_a_convertir()
    unite_depart = input("Entrez l'unité de départ (kg, g, mg, dag, cg, hg, dg, q, t) : ").strip().lower()
    unite_arrivee = input("Entrez l'unité d'arrivée (kg, g, mg, dag, cg, hg, dg, q, t) : ").strip().lower()

    valeur_convertie = conversion_masse(valeur, unite_depart, unite_arrivee)
    print(f"{valeur} {unite_depart} = {valeur_convertie} {unite_arrivee}")
