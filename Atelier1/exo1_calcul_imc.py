
def message_imc(imc: float) -> str :
    """
    Retourne la correspondance de la masse selon l'IMC.  
    """
    if(imc < 16.5):
        return "Denutrition ou famine"
    elif imc <= 18.5 :
        return "Maigreur"
    elif imc <= 25 :
        return "Corpulence normale"
    elif imc <= 30 :
        return "Surpoids"
    elif imc <= 35 : 
        return "Obesité sevère"
    else:
        return "obesité morbite"


def demander_masse()->float:
    """ Demander et valide l'entrée de la masse de l'utilisateur """

    while True:
        try:
            return float(input("Entrez votre masse en kg : "))
        except ValueError:
            print("Entrée invalide. Veuillez entrer un nombre !")
    



# LA FONCTION MAIN 
if __name__ == "__main__":
    imc = demander_masse()
    print(message_imc(imc))

