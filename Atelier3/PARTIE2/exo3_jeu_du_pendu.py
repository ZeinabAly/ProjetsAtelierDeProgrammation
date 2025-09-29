""" 
EXERCICE 3 - Jeu du pendu 
L'objectif de cet exercice est de coder le jeu du pendu.  
Il est basé sur les notions suivantes : 
• les structures conditionnelles 
• les structures itératives 
• les chaînes de caractères 
• la gestion (lecture/écriture) des fichiers 
Question 1. Début du jeu 
Ecrivez une fonction places_lettre(ch : str, mot : str) -> list  
Cette fonction comporte deux paramètres: un caractère ch et une chaine de caractères mot. La fonction 
recherche si le caractère char est présent dans la chaine mot et renvoie une liste vide si le caractère 
n'est pas présent et sinon le ou les indices désignants sa place dans le mot. 
Exemple : 
• placesLettre('b','bonjour')-> [0] 
• placesLettre('a','bonjour')-> [] 
• placesLettre('m','maman')-> [0,2] 
Ecrivez une fonction de test qui demande à l'utilisateur une lettre (un caractère) et un mot et affiche la 
place du caractère dans le mot après appel de la fonction place_lettre. 
Question 2. Affichage 
Ecrivez une fonction qui prend en paramètre un mot outputStr(mot:str, lpos:list)-> str et qui renvoie 
une chaîne de caractères comprenant tous les caractères de la chaine mot ou certains caractères 
remplacés par des tirets. lpos contient une liste d’entiers représentants les indices des caractères de la 
chaîne mot à afficher. 
• Si lpos est la liste vide, la fonction renvoie une chaine de même longueur que mot avec 
uniquement des tirets  
• Si lpos=[0,1,2,...len(mot)-1], la fonction renvoie la chaine mot en entier 
• Dans tous les autres cas, la fonction renvoie une chaine comportant des tirets pour tous les 
indices non présents dans lpos: 
Exemple : 
• outputStr('bonjour',[])-> '_ _ _ _ _ _ _' 
• outputStr('bonjour',[0])-> 'b _ _ _ _ _ _'  
• outputStr('bonjour',[0,1,4])-> 'b o _ _ o _ _'  
• outputStr('bon',[0,1,2])-> 'b o n' 
• outputStr('maman'[1,3])-> '_ a _ a _' 
Question 3. Programme principal 
Ecrivez une fonction runGame() qui sera votre programme principal, il doit : 
• Déclarer une liste de mots 
• Tirer aléatoirement un mot de la liste 
• Afficher la chaine de tirets représentant le nombre de caractère du mot sous la forme : paris = 
_ _ _ _ _ , utiliser la fonction outputStr() 
• Jusqu’à ce que le mot soit trouvé ou le pendu dessiné (5 erreurs) : 
o Demander à l’utilisateur une lettre 
o Rechercher la place de la lettre dans le mot en utilisant la fonction placesLettre() 
o Afficher l’état actuel du mot (‘_ _ a _ m’) 
o Afficher le dessin du pendu correspondant complété en cas d’erreur (sorties C1, C2, 
C3, C4 ou C5)  
o Afficher le nombre de coups restants 
### exemple de liste de mots [‘paris’,’londre’,’madrid’,’berlin’,’new-york’]  
lst =[‘paris’,’londres’,’madrid’,’berlin’,’new-york’] 
#### code qui permet de tirer aléatoirement un entier entre 1 et len(lst) 
import random 
lst_len = len(lst) 
iRand = random.randint(1, lst_len) 
#### exemple de sorties (vous pouvez améliorer)  
C5 = "|---] " 
C4 = "| O " 
C3 = "| T " 
C2 = "|/ \ " 
C1 = "|______" 
Question 4. Gestion des fichiers 
Ecrivez une fonction build_list(fileName : str) -> list qui prend en paramètre un nom de fichier et 
construit automatiquement la liste des mots.  
Pour cela créez un fichier manuellement contenant les capitales du monde source 
https://fr.wikipedia.org/wiki/Liste_des_capitales_du_monde 
/wiki/Liste_des_capitales_du_monde) 
Attention, il va falloir appliquer des traitements : 
(https://fr.wikipedia.org 
• str.split("\t") permet de couper une chaîne de caractère à chaque tabulation 
• str.lower() permet de mettre une lettre en minuscule 
#### lire un fichier 
file = open("capitales.txt", "r") 
content = file.readlines() 
file.close() 
Modifiez votre programme principal pour utiliser cette nouvelle fonction. 
Question 5. Niveau de difficulté 
Proposez à l'utilisateur un niveau de difficulté, pour cela nous allons utiliser une nouvelle structure de 
données nommée dictionnaire (dict en python) qui permet  de stocker des couples (tuples) constitués 
d’une clé (key) associée à une valeur (value). 
Dans notre cas la clé sera donnée par la taille des mots et la valeur sera une liste des mots ayant la 
taille donnée par la clé.
Exemple sur la base de la liste lst définie précédemment :  
dictionnaire_mots={5:['paris'],6:['madrid','berlin'],7:['londres','newyor
 k']} 
#Pour obtenir la liste des mots de 6 lettres il suffit alors de faire 
dictionnaire_mots[6] 
Ecrivez une fonction build_dict(lst: list) -> dict qui prend en paramètre une liste de mots et construit 
automatiquement le dictionnaire. 
Ecrivez une fonction select_word(sorted_words:dict, word_len:int)->str qui prend en paramètre le 
dictionnaire précédemment créé et retourne un mot choisi au hasard dans la liste des mots de taille 
word_len. 
Adaptez ensuite votre programme principal pour proposer à l’utilisateur de jouer en sélectionnant un 
niveau de diffculté. Les différents niveaux proposés seront :  
• niveau ‘easy’ taille du mot < 7 
• niveau ‘normal’ 6 < taille du mot < 9 
• niveau ‘hard’ taille du mot > 8
"""

#1. Fonction places_lettre

def places_lettre(ch: str, mot: str) -> list:
    """Renvoie la liste des indices où ch apparaît dans mot."""
    return [i for i, c in enumerate(mot) if c == ch]

# Fonction de test
def test_places_lettre():
    ch = input("Entrez une lettre : ")
    mot = input("Entrez un mot : ")
    print("Indices :", places_lettre(ch, mot))


#2. Fonction outputStr
def outputStr(mot: str, lpos: list) -> str:
    if not lpos:
        return ' '.join(['_' for _ in mot])
    return ' '.join([mot[i] if i in lpos else '_' for i in range(len(mot))])



#3. Programme principal runGame
import random

def runGame():
    lst = ['paris', 'londres', 'madrid', 'berlin', 'new-york']
    mot = random.choice(lst)
    lpos = []
    erreurs = 0
    dessins = ["|______", "|/ \\", "| T ", "| O ", "|---] "]
    print("Mot à deviner :", outputStr(mot, lpos))
    while erreurs < 5 and set(lpos) != set(range(len(mot))):
        ch = input("Proposez une lettre : ")
        pos = places_lettre(ch, mot)
        if pos:
            lpos += [i for i in pos if i not in lpos]
            print("Bien joué !")
        else:
            erreurs += 1
            print("Raté !")
            print("Dessin :", dessins[5-erreurs])
        print("Mot :", outputStr(mot, lpos))
        print("Coups restants :", 5-erreurs)
    if set(lpos) == set(range(len(mot))):
        print("Bravo, tu as gagné !")
    else:
        print("Perdu ! Le mot était :", mot)



#4. Fonction pour lire un fichier de mots
def build_list(fileName: str) -> list:
    with open(fileName, "r", encoding="utf-8") as file:
        return [ligne.strip().lower() for ligne in file if ligne.strip()]
    


#5. Dictionnaire de mots par taille et sélection par niveau
def build_dict(lst: list) -> dict:
    d = {}
    for mot in lst:
        d.setdefault(len(mot), []).append(mot)
    return d

def select_word(sorted_words: dict, word_len: int) -> str:
    import random
    return random.choice(sorted_words[word_len])


#Exemple d’adaptation pour le niveau :
