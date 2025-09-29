import random

""" 
EXERCICE 3 - Jeu du pendu 
"""
# ------------------ QUESTION 1 : Début du jeu ------------------
""" Ecrire une fonction places_lettre(ch : str, mot : str) -> list """

def places_lettre(ch : str, mot : str) -> list:
    """ Renvoie la liste des positions de la lettre ch dans le mot """
    position = []
    for i in range(len(mot)):
        if mot[i] == ch:
            position.append(i)
    return position


# ------------------ QUESTION 2 : Affichage ------------------

""" Ecrire une fonction qui prend en paramètre un mot outputStr(mot:str, lpos:list)-> str et qui renvoie 
une chaîne de caractères comprenant tous les caractères de la chaine mot ou certains caractères 
remplacés par des tirets, la fonction renvoie une chaine comportant des tirets pour tous les 
indices non présents dans lpos:"""


def outputStr(mot:str, lpos:list)-> str:
    """ Renvoie une chaine comportant des tirets pour tous les 
    indices non présents dans lpos"""

    resultat = ''
    for i in range(len(mot)):
        if i in lpos:
            resultat += mot[i]
        else:
            resultat += '-'
    return resultat



# ------------------ QUESTION 4 : Gestion des fichiers  ------------------
""" Ecrire une fonction build_list(fileName : str) -> list qui prend en paramètre un nom de fichier et 
construit automatiquement la liste des mots.  """


def build_list(fileName : str) -> list:
    """ Construit automatiquement la liste des mots à partir d'un fichier """
    mots = []
    try:
        with open(fileName, 'r', encoding="UTF-8") as f:
            for line in f:
                mots.append(line.strip())

        return mots
    except FileNotFoundError:
        print(f"Le fichier {fileName} n'a pas été trouvé.")
        return []




# ------------------ QUESTION 5 : Niveau de difficulté ------------------

""" Ecrire une fonction build_dict(lst: list) -> dict qui prend en paramètre une liste de mots et construit 
automatiquement le dictionnaire. 
Ecrire une fonction select_word(sorted_words:dict, word_len:int)->str qui prend en paramètre le 
dictionnaire précédemment créé et retourne un mot choisi au hasard dans la liste des mots de taille 
word_len. """


def build_dict(lst: list) -> dict:
    """Construit un dictionnaire regroupant les mots par longueur"""
    dictionnaire = {}
    for mot in lst:
        taille = len(mot)
        if taille not in dictionnaire:
            dictionnaire[taille] = []
        dictionnaire[taille].append(mot)
    return dictionnaire

def select_word(sorted_words: dict, word_len: int) -> str:
    """Retourne un mot choisi au hasard dans la liste correspondant à la longueur"""
    return random.choice(sorted_words[word_len])




# ------------------ QUESTION 3 : Programme principal du jeu ------------------
def runGame(dictionnaire:dict)-> None:
    print("Bienvenue dans le jeu du pendu !")

    
    # Choix du niveau
    niveau = input("Choisissez un niveau (easy, normal, hard) : ").lower()
    longueurs = []
    if niveau == "easy":
        longueurs = [l for l in dictionnaire.keys() if l < 7]
    elif niveau == "normal":
        longueurs = [l for l in dictionnaire.keys() if 6 < l < 9]
    elif niveau == "hard":
        longueurs = [l for l in dictionnaire.keys() if l > 8]
    else:
        print("Niveau invalide, easy par défaut")
        longueurs = [l for l in dictionnaire.keys() if l < 7]


    # Vérification
    if not longueurs:
        print("Aucun mot disponible pour ce niveau, le jeu passe en mode 'easy'.")
        longueurs = [l for l in dictionnaire.keys() if l < 7]


    # Tirage d'une longueur et d'un mot au hasard
    taille_choisie = random.choice(longueurs)
    motChoisi = select_word(dictionnaire, taille_choisie)

    dessinPendu = ["|______", "|/ \\ ", "| T ", "| O ", "|---] "]
    erreur = 0
    maxErreur = 5
    listeLettres = []
    affichageErr = ""
    placeLettres = []

    # Boucle du jeu
    while erreur < maxErreur:

        lettre = input("Donnez une lettre : ").lower()

        while lettre not in 'abcdefghijklmnopqrstuvwxyz' or len(lettre) != 1:
            lettre = input("Donnez une lettre valide : ").lower()

        if lettre in motChoisi:
            if lettre not in listeLettres:
                listeLettres.append(lettre)
                placeLettres += places_lettre(lettre, motChoisi)
                print(outputStr(motChoisi, placeLettres))
            else:
                print("Lettre déjà proposée.")
        else:
            erreur += 1
            affichageErr += "\n" + dessinPendu[erreur - 1]
            print("Lettre incorrecte !")
            print(affichageErr)
            print(f"Il vous reste {maxErreur - erreur} essais.")

        # Vérifier si le mot est trouvé
        if sorted(placeLettres) == list(range(len(motChoisi))):
            print(f"Félicitations ! Vous avez trouvé le mot : {motChoisi}")
            break

    if erreur == maxErreur:
        print(f"Vous avez perdu ! Le mot était : {motChoisi}")


# ------------------ MAIN ------------------
if __name__ == "__main__":
    # Exemple avec liste de mots directement
    liste_mots = ['paris','londres','madrid','berlin','newyork']
    dictionnaire = build_dict(liste_mots)
    runGame(dictionnaire)

    



