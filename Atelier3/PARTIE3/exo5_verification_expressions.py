""" 
EXERCICE 5 - Vérification d'expressions arithmétiques  
1) Définissez les fonctions suivantes :
fonction ouvrante (car) admettant un paramètre car de type caractère et renvoyant un 
booléen indiquant si le caractère est une parenthèse, un crochet ou une accolade ouvrante 
− fonction fermante (car) admettant un paramètre car de type caractère et renvoyant un 
booléen indiquant  si le caractère est une parenthèse, un crochet ou une accolade fermante 
− fonction renverse (car) admettant un paramètre car de type caractère et renvoyant un 
caractère.  Selon que le paramètre soit une parenthèse, un crochet ou une accolade fermante, 
la fonction renvoie une parenthèse, un crochet ou une accolade ouvrante. Si le paramètre est 
un nombre, un espace, un opérateur ou une parenthèse, accolade ou crochet ouvrants, la 
fonction renvoie le caractère lui-même. 
− fonction operateur (car) admettant un paramètre de type caractère et renvoyant un booléen 
indiquant si le caractère est un opérateur (+, * ou -) 
− fonction  nombre (car) admettant un paramètre car de type chaîne de caractère et renvoyant 
un booléen indiquant si la chaine est un nombre c'est-à-dire qu’elle ne comporte que des 
caractères numériques (vous pourrez utiliser la méthode python isdigit) 
− fonction caractere_valide(car)  admettant un paramètre car de type caractère et renvoyant 
vrai si le caractères est un caractère valide dans une expression arithmétique: parenthèse, 
crochet, accolade, chiffre, opérateur ou espace 
2) Définissez une fonction  verif_parenthese(expression)  qui  admet un paramètre expression 
de type chaîne de caractère et renvoie un booléen indiquant si l’expression arithmétique 
contenue dans le texte est valide (ne comportant que des caractères valides) et correctement 
parenthésée ou non. 
Le principe de l’algorithme à implémenter est le suivant : 
− On initialise une liste vide P (la "pile") 
− On parcourt le texte de gauche à droite. On empile chaque parenthèse, crochet ou 
accolade ouvrante rencontrée (méthode append).  
− A chaque parenthèse, crochet ou accolade fermante rencontrée, si le caractère situé 
au sommet de la pile P (caractère situé dans la dernière case de P) est bien la 
parenthèse, crochet ou accolade ouvrante associée à la parenthèse fermante 
considérée, on dépile (méthode pop). 
Avant de programmer la méthode, faites fonctionner l’algorithme à la main sur quelques 
exemples afin d’identifier notamment les conditions d’arrêt : 
(3+2) * 6-1 
((3+2)*6-1 
(5+7]*12 
Indications: Les listes python constitue une implémentation de la structure de données Pile - création d'une pile p=[] - test d'une pile vide: p est vide si len(p)==0 - sommet de p = p[-1] - empiler un élément a: p.append(a) - depiler: p.pop() 
"""


# 1. Fonctions de base

def ouvrante(car):
    """Vrai si car est une parenthèse, un crochet ou une accolade ouvrante."""
    return car in "([{"

def fermante(car):
    """Vrai si car est une parenthèse, un crochet ou une accolade fermante."""
    return car in ")]}"

def renverse(car):
    """Renvoie l'ouvrante associée à une fermante, sinon le caractère lui-même."""
    d = {')': '(', ']': '[', '}': '{'}
    return d.get(car, car)

def operateur(car):
    """Vrai si car est un opérateur +, * ou -."""
    return car in "+*-"

def nombre(car):
    """Vrai si car est une chaîne composée uniquement de chiffres."""
    return car.isdigit()

def caractere_valide(car):
    """Vrai si car est un caractère valide dans une expression arithmétique."""
    return car in "0123456789()+*-[]{} "  # chiffres, opérateurs, parenthèses, crochets, accolades, espace

# 2. Vérification de parenthésage et de validité

def verif_parenthese(expression):
    pile = []
    for car in expression:
        if not caractere_valide(car):
            return False
        if ouvrante(car):
            pile.append(car)
        elif fermante(car):
            if not pile or pile[-1] != renverse(car):
                return False
            pile.pop()
    return len(pile) == 0

# Exemples de tests
if __name__ == "__main__":
    print(verif_parenthese("(3+2) * 6-1"))    # True
    print(verif_parenthese("((3+2)*6-1"))     # False
    print(verif_parenthese("(5+7]*12"))       # False
    print(verif_parenthese("{[3+2]*(4-1)}"))  # True