"""" 
Exercice 7 - Tests, recherche d'erreurs 
Question 1 :  
On considère une fonction present(L,e) qui admet en paramètres une liste 
d'entiers L et un nombre entier e et retourne un booléen True si l'élément e est présent dans 
la liste L et False sinon.  
Définissez une fonction test_present(present:callable) qui admet en paramètre une 
fonction present  et effectue les tests successifs suivants: - 
Appel de la fonction present sur une liste vide et affichage "SUCCES : test liste 
vide" si la fonction renvoie False et   "ECHEC: test liste vide" si la fonction 
renvoie True. - 
Question 2 :  
Appels successifs de la fonction present sur une liste d'entiers L comportant 
environ 10 valeurs dans 4 cas: 
• un entier situé en debut de liste (position 0): "test debut" 
• un entier situé en fin de liste: "test fin" 
• un entier situé en milieu de liste: "test milieu" 
• un entier non présent dans la liste: "test absence" 
Pour chacun de ces cas, un message "SUCCES: test ..." ou "ECHEC: test ..." sera 
affiché. 
Testez le fonctionnement de votre fonction de test sur les quatre versions de 
la fonction present(L,e) proposées ci-dessous. Ces fonctions sont toutes fausses! 

Question 3 :  
En vous aidant des résultats de tests, étudiez à présent le code de chacune 
des versions, identifiez les erreurs commises et proposez des corrections. 
#VERSION 1 
def present1 (L, e) : 
for i in range (0, len(L), 1) :  
if (L[i] == e) :  
return(True) 
else :  
return (False)  
return (False)  
#VERSION 2 
def present2 (L, e) : 
b=True 
for i in range (0, len(L), 1) :  
if (L[i] == e) :  
b=True 
else :  
b=False 
return (b) 
#VERSION 3 
def present3 (L, e) :

b=True 
 for i in range (0, len(L), 1) :  
  return (L[i] == e)   
 
#VERSION 4 
def present4 (L, e) : 
 b=False 
 i=0 
 while (i<len(L) and b) :  
  if (L[i] == e) :  
   b=True 
 return (b) 
 
Question 4 :  On considère à présent une fonction pos admettant en paramètre une liste 
d'entiers L et un entier e, et retournant la liste des positions d'apparition de e dans L: 
Ex= Lres=pos([3,4,5,7,2,7], 7) = [3,5] 
1) Définissez une fonction test_pos(fonctionPos) de test similaire à la fonction 
test_present de la question précédente  
2) Utilisez votre fonction test_pos pour tester les quatre versions de la fonction pos 
proposées ci-dessous. 
3) Pour chacune des versions, identifiez les erreurs commises et proposez des 
corrections. 
 
#VERSION 1 
def pos1(L, e) : 
 Lres = list(L) 
 for i in range (0, len(L), 1) : 
  if (L[i] == e) : 
   Lres += [i]  
 return Lres 
 
# VERSION 2 
def pos2(L, e) : 
 Lres = list(L) 
 for i in range (0, len(L), 1) : 
  if (L[i] == e) : 
   Lres[i] = i  
 return Lres 
 
# VERSION 3 
def pos3(L, e) : 
 nb= L.count(e) 
 Lres = [0]*nb 
 for i in range (0, len(L), 1) : 
  if (L[i] == e) : 
   Lres.append(i)  
 return Lres 
 
# VERSION 4 
def pos4(L, e) : 
 nb= L.count(e) 
 Lres = [0]*nb 
 j=0 
for i in range (0, len(L), 1) : 
if (L[i] == e) : 
Lres[j]= i 
return Lres 
"""


""" Question 1 : Fonction de test pour present """
def test_present(present):
    # Test liste vide
    if present([], 5) == False:
        print("SUCCES : test liste vide")
    else:
        print("ECHEC : test liste vide")


""" Question 2 : Tests sur une liste de 10 entiers"""
def test_present(present):
    # Test liste vide
    if present([], 5) == False:
        print("SUCCES : test liste vide")
    else:
        print("ECHEC : test liste vide")
    # Liste de test
    L = [3, 7, 9, 2, 8, 5, 1, 4, 6, 0]
    # Début
    if present(L, 3):
        print("SUCCES : test debut")
    else:
        print("ECHEC : test debut")
    # Fin
    if present(L, 0):
        print("SUCCES : test fin")
    else:
        print("ECHEC : test fin")
    # Milieu
    if present(L, 8):
        print("SUCCES : test milieu")
    else:
        print("ECHEC : test milieu")
    # Absence
    if not present(L, 99):
        print("SUCCES : test absence")
    else:
        print("ECHEC : test absence")


""" Question 3 : Analyse et correction des versions de present
Version 1 (Erreur : retourne trop tôt, ne teste que le premier élément)"""


def present1(L, e):
    for i in range(0, len(L), 1):
        if L[i] == e:
            return True
        else:
            return False
#return False

# Correction :
def present1_corr(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
    return False


""" Version 2 (Erreur : la variable b est écrasée à chaque tour)"""
def present2(L, e):
    b = True
    for i in range(0, len(L), 1):
        if (L[i] == e):
            b = True
        else:
            b = False
    return b
# Correction :
def present2_corr(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
    return False


""" Version 3 (Erreur : retourne dès le premier élément)"""

def present3(L, e):
    b = True
    for i in range(len(L)):
        return (L[i] == e)
# Correction :
def present3_corr(L, e):
    for i in range(len(L)):
        if L[i] == e:
            return True
    return False



""" Version 4 (Erreur : la boucle ne s’exécute jamais car b=False)"""
def present4(L, e):
    b = False
    i = 0
    while (i < len(L) and b):
        if L[i] == e:
            b = True
    return b
# Correction :
def present4_corr(L, e):
    i = 0
    while i < len(L):
        if L[i] == e:
            return True
        i += 1
    return False



""" Question 4 : Fonction de test pour pos"""

def test_pos(fonctionPos):
    # Test liste vide
    if fonctionPos([], 5) == []:
        print("SUCCES : test liste vide")
    else:
        print("ECHEC : test liste vide")
    L = [3, 4, 5, 7, 2, 7]
    # Début
    if fonctionPos(L, 3) == [0]:
        print("SUCCES : test debut")
    else:
        print("ECHEC : test debut")
    # Fin
    if fonctionPos(L, 2) == [4]:
        print("SUCCES : test fin")
    else:
        print("ECHEC : test fin")
    # Milieu
    if fonctionPos(L, 5) == [2]:
        print("SUCCES : test milieu")
    else:
        print("ECHEC : test milieu")
    # Plusieurs positions
    if fonctionPos(L, 7) == [3, 5]:
        print("SUCCES : test plusieurs positions")
    else:
        print("ECHEC : test plusieurs positions")
    # Absence
    if fonctionPos(L, 99) == []:
        print("SUCCES : test absence")
    else:
        print("ECHEC : test absence")



""" Analyse et correction des versions de pos
Version 1 (Erreur : Lres commence avec la copie de L)"""

def pos1(L, e):
    Lres = list(L)
    for i in range(len(L)):
        if L[i] == e:
            Lres += [i]
    return Lres
# Correction :
def pos1_corr(L, e):
    Lres = []
    for i in range(len(L)):
        if L[i] == e:
            Lres.append(i)
    return Lres


""" Version 2 (Erreur : modifie la copie de L, pas une liste d’indices)"""
def pos2(L, e):
    Lres = list(L)
    for i in range(len(L)):
        if L[i] == e:
            Lres[i] = i
    return Lres
# Correction :
def pos2_corr(L, e):
    Lres = []
    for i in range(len(L)):
        if L[i] == e:
            Lres.append(i)
    return Lres


""" Version 3 (Erreur : crée une liste de zéros puis ajoute les indices) """
def pos3(L, e):
    nb = L.count(e)
    Lres = [0] * nb
    for i in range(len(L)):
        if L[i] == e:
            Lres.append(i)
    return Lres
# Correction :
def pos3_corr(L, e):
    Lres = []
    for i in range(len(L)):
        if L[i] == e:
            Lres.append(i)
    return Lres

""" Version 4 (Erreur : n’incrémente pas j, donc écrase toujours la première case)"""

def pos4(L, e):
    nb = L.count(e)
    Lres = [0] * nb
    j = 0
    for i in range(len(L)):
        if L[i] == e:
            Lres[j] = i
    return Lres
# Correction :
def pos4_corr(L, e):
    Lres = []
    for i in range(len(L)):
        if L[i] == e:
            Lres.append(i)
    return Lres