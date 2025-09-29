""" EXERCICE4: AIDE AU SCRABLE"""

""" Définir une fonction mot_correspond(mot, motif)  qui renvoie True ou False suivant que 
la chaine de caractère mot correspond, ou pas, à la chaine de caractères motif donnée.  """


def mot_correspond(mot, motif):
    """ Prend un prend en paramatre un mot et un motif 
    et retourne true ou false si le mot correspond au motif """

    if len(mot) != len(motif):
        return False
    for i in range(len(mot)):
        # il faut que le caractère du motif soit identique à celui du mot, à la même position
        if motif[i] != '.' and mot[i] != motif[i]:
            return False
    return True

# Tests
print(mot_correspond("tarte", "t..t."))    # True
print(mot_correspond("cheval", "c..v..l")) # False
print(mot_correspond("cheval", "c..v.l"))  # True


### 2- fonction presente(lettre, mot)
def presente(lettre:str, mot:str)->bool:
    """ Renvoie un entier représentant  l’indice de la 
    lettre passée en paramètre dans la chaine de caractères mot. La fonction renvoie -1 si la lettre 
    n’est pas trouvée"""

    for i in range(len(mot)):
        if mot[i] == lettre:
            return i
    return -1

# Tests
print(presente("a", "banana"))  # 1
print(presente("z", "banana"))  # -1


###3- fonction mot_possible(mot, lettres)

def mot_possible(mot:str, lettres:str)->bool:
    """  renvoie True ou False suivant que le 
    mot peut s'obtenir avec les lettres passées en paramètres. Ces lettres sont fournies à la 
    fonction sous la forme d'une chaîne de caractères. Par exemple : 
    >>> mot_possible("lapin", "abilnpq") """

    lettres_disponibles = list(lettres)  # on transforme en liste pour pouvoir retirer des lettres
    for l in mot:
        pos = presente(l, lettres_disponibles)
        if pos == -1:
            return False
        else:
            lettres_disponibles.pop(pos)  # on retire cette lettre pour éviter les doublons
    return True

# Tests
print(mot_possible("lapin", "abilnpq"))      # True
print(mot_possible("cheval", "abilnpq"))     # False
print(mot_possible("chapeau", "abcehpuv"))   # False
print(mot_possible("chapeau", "abcehpuva"))  # True


##4- MOT OPTIMAUX

def mot_optimaux(dico:dict, lettres:str)->list:
    """  Renvoie la liste des mots de longueur 
    maximale présents dans la liste dico  que l'on peut faire avec les lettres passées en paramètre 
    dans la chaine de caractères lettres """

    mots_max = []
    max_len = len(lettres)
    for taille in range(max_len, 0, -1):  # on commence par la longueur max
        if taille in dico:
            for mot in dico[taille]:
                if mot_possible(mot, lettres):
                    mots_max.append(mot)
        if mots_max:
            return mots_max  # dès qu'on trouve des mots max, on renvoie la liste
    return []

# Exemple d'utilisation
dico = {
    5: ['paris', 'lapin'],
    6: ['cheval', 'berlin'],
    7: ['londres', 'chapeau']
}

print(mot_optimaux(dico, "abcehpuva"))  # ['chapeau']
