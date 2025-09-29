""" 
EXERCICE 2 - Mots croisés """


# 1. mots_Nlettres
def mots_Nlettres(lst_mot:list, n:str):
    nList = []
    for mot in lst_mot:
        if len(mot) == n:
            nList.append(mot)
    return nList
    

# 2. commence_par
def commence_par(mot, prefixe):
    return mot.startswith(prefixe)

# 3. finit_par
def finit_par(mot, suffixe):
    return mot.endswith(suffixe)

# 4. finissent_par
def finissent_par(lst_mot, suffixe):
    nList = []
    for mot in lst_mot:
        if mot.endswith(suffixe):
            nList.append(mot)
    return nList

# 5. commencent_par
def commencent_par(lst_mot, prefixe):
    return [mot for mot in lst_mot if mot.startswith(prefixe)]

# 6. liste_mots (sans boucle ni if)
def liste_mots(lst_mot, prefixe, suffixe, n):
    """ Renvoie la liste des mots 
    présents dans lst_mot qui  commencent par prefixe,  se terminent par suffixe et  contiennent 
    exactement n lettres
    """
    
    finissent_parPrefixe = finissent_par(lst_mot, prefixe)
    commence_par_parSuffixe = commencent_par(lst_mot, suffixe)
    contiennent_n_lettres = mots_Nlettres(lst_mot, n)

    # Intersection des trois listes
    return list(set(finissent_parPrefixe) & set(commence_par_parSuffixe) & set(contiennent_n_lettres))
    
    # return list(filter(lambda mot: mot.startswith(prefixe) and mot.endswith(suffixe) and len(mot) == n, lst_mot))

# 7. dictionnaire
def dictionnaire(fichier):
    with open(fichier, "r", encoding="utf-8") as f:
        return [ligne.strip() for ligne in f if ligne.strip()]

# Procédure de test
def test_exercice1():
    lst_mot = ["jouer","bonjour", "punir", "jour", "aurevoir", "revoir", "pouvoir", "cour", "abajour", "finir", "aimer"]
    print("Mots de 5 lettres :", mots_Nlettres(lst_mot, 5))
    print("Commence par 'jouer' :", commence_par("jouer", "jou"))
    print("Finit par 'voir' :", finit_par("revoir", "voir"))
    print("Finissent par 'ir' :", finissent_par(lst_mot, "ir"))
    print("Commencent par 'a' :", commencent_par(lst_mot, "a"))
    print("Liste mots (a, r, 5) :", liste_mots(lst_mot, "a", "r", 5))
    # Test dictionnaire : print(dictionnaire("littre.txt"))




# Exemple d'appel de la procédure de test
if __name__ == "__main__":
    test_exercice1()