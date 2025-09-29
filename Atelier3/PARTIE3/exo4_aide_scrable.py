""" 
EXERCICE 4 - Aide scrabble 
1. Définissez une fonction mot_correspond(mot, motif)  qui renvoie True ou False suivant que 
la chaine de caractère mot correspond, ou pas, à la chaine de caractères motif donnée.  
Un motif est une chaîne de caractères pouvant contenir des « jokers », représentés par le caractère 
".", pouvant remplacer n'importe quelle lettre. Ainsi, on aura :  
>>> mot_correspond("tarte", "t..t.") 
True 
>>> mot_correspond("cheval", "c..v..l") 
False 
>>> mot_correspond("cheval", "c..v.l") 
True 
2. Définissez une fonction presente(lettre, mot) qui renvoie un entier représentant  l’indice de la 
lettre passée en paramètre dans la chaine de caractères mot. La fonction renvoie -1 si la lettre 
n’est pas trouvée. 
3. Définissez une fonction mot_possible(mot, lettres)  qui renvoie True ou False suivant que le 
mot peut s'obtenir avec les lettres passées en paramètres. Ces lettres sont fournies à la 
fonction sous la forme d'une chaîne de caractères. Par exemple : 
>>> mot_possible("lapin", "abilnpq") 
True 
>>> mot_possible("cheval", "abilnpq") 
False 
Contrainte: votre fonction devra appeler la fonction presente de la question 2 pour tester la 
présence de chaque lettre du mot dans la liste lettres. 
Au Scrabble, les joueurs cherchent à former des mots avec un ensemble de lettres données. Ces 
lettres sont inscrites sur des jetons. Au début et tout au long de la partie, les joueurs piochent des jetons. 
Chacun dispose ainsi d'une "main" composée de la liste de toutes les lettres inscrites sur les jetons qu'il 
a piochés.  Nous pourrions envisager d'avoir recours aux fonctions précédentes pour aider un joueur à 
construire des mots à partir des lettres dont il dispose dans sa "main". Vérifiez que votre fonction 
renvoie bien les valeurs correctes dans ces exemples : 
>>> mot_possible ("chapeau", "abcehpuv")      False 
>>> mot_possible ("chapeau", "abcehpuva")   True 
Au lieu de simplement regarder si une lettre apparaît dans le mot, il faut  en effet compter le 
nombre de fois où cette lettre apparaît.  Si votre fonction mot_possible ne renvoie pas un résultat 
correct, modifiez la en conséquence. 
4. Définissez  la fonction mot_optimaux(dico, lettres) qui renvoie la liste des mots de longueur 
maximale présents dans la liste dico  que l'on peut faire avec les lettres passées en paramètre 
dans la chaine de caractères lettres. 
Utilisez la fonction mots_Nlettres de l'exercice 1 pour générer successivement des listes de mots 
d'une  longueur donnée en commençant par la longueur maximum (nombre de lettres présentes 
dans la chaine lettres) 
Testez en utilisant la fonction dictionnaire de l'exercice 1 pour créer la liste dico à  
partir du fichier littre.txt.
"""


# 1. mot_correspond
def mot_correspond(mot, motif):
    if len(mot) != len(motif):
        return False
    for i in range(len(mot)):
        if motif[i] != '.' and mot[i] != motif[i]:
            return False
    return True

# 2. presente
def presente(lettre, mot):
    for i in range(len(mot)):
        if mot[i] == lettre:
            return i
    return -1

# 3. mot_possible
def mot_possible(mot, lettres):
    lettres_dispo = list(lettres)
    for lettre in mot:
        idx = presente(lettre, lettres_dispo)
        if idx == -1:
            return False
        lettres_dispo.pop(idx)
    return True

# 4. mot_optimaux
def mots_Nlettres(lst_mot, n):
    return [mot for mot in lst_mot if len(mot) == n]

def mot_optimaux(dico, lettres):
    max_len = len(lettres)
    for n in range(max_len, 0, -1):
        mots_candidats = mots_Nlettres(dico, n)
        mots_valides = [mot for mot in mots_candidats if mot_possible(mot, lettres)]
        if mots_valides:
            return mots_valides
    return []

# Exemple d'utilisation :
if __name__ == "__main__":
    print(mot_correspond("tarte", "t..t."))      # True
    print(mot_correspond("cheval", "c..v..l"))   # False
    print(mot_correspond("cheval", "c..v.l"))    # True

    print(presente('a', 'bonjour'))              # -1
    print(presente('b', 'bonjour'))              # 0
    print(presente('m', 'maman'))                # 0

    print(mot_possible("lapin", "abilnpq"))      # True
    print(mot_possible("cheval", "abilnpq"))     # False
    print(mot_possible("chapeau", "abcehpuv"))   # False
    print(mot_possible("chapeau", "abcehpuva"))  # True

    # Pour mot_optimaux, il faut une liste de mots (dico)
    dico = ["lapin", "pain", "plan", "chapeau", "pave", "pavee"]
    print(mot_optimaux(dico, "abcehpuva"))       # ['chapeau']