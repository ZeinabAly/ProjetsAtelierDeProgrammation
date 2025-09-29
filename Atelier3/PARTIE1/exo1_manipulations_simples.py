""" 
1. Ecrire une fonction full_name(str_arg:str)->str qui prend en paramètre une 
chaine de caractère de type ‘nom prenom’ et qui renvoie la même chaîne avec le nom en 
majuscule et le prénom avec la première lettre seulement en majuscule.  
Exemple :  
str_variable2test = ‘bisgambiglia paul’ 
full_name(str_variable2test) doit renvoyer ‘BISGAMBIGLIA Paul’  
2. Ecrire une fonction is_mail(str_arg:str)->(int,int) qui prend en paramètre une chaine de 
caractère de type adresse mail ‘bisgambiglia@univ-corse.fr’ et qui renvoie un tuple composé 
des codes suivants : (validité, code erreur)  
a. (1, x)  x n’est pas important, le mail est valide  
b. (0, 1) le mail n’est pas valide, le corp n’est pas valide (bisgambiglia) 
c. (0, 2) le mail n’est pas valide, il manque l’@   
d. (0, 3) le mail n’est pas valide, le domaine n’est pas valide (univ-corse) 
e. (0, 4) le mail n’est pas valide, il manque le .  
Exemples :  
str_variable2test = ‘bisgambiglia_paul@univ-corse.fr’ 
is_mail(str_variable2test) doit renvoyer (1,0) 
str_variable2test = ‘bisgambiglia_paulOuniv-corse.fr’ 
is_mail(str_variable2test) doit renvoyer (0,2) 
str_variable2test = ‘bisgambiglia_paul@univ-corsePOINTfr’ 
is_mail(str_variable2test) doit renvoyer (0,4) 
str_variable2test = ‘@univ-corse.fr’ 
is_mail(str_variable2test) doit renvoyer (0,1) 
Conseil : regardez les fonctions de manipulation de string et les conventions d’écriture des adresses 
mail. On les simplifiera comme suit :  
Une adresse mail est de la forme corps@domaine. 
Le corps du mail : - - - - 
ne doit pas contenir ‘.’ en premier ou dernier caractère; 
ne doit pas contenir deux ‘.’ consécutifs ; 
peut contenir ‘-’ ou ‘_’; 
peut contenir des lettres et des chiffres. 
Le domaine : - - 
ne doit pas contenir ‘.’ en premier ou dernier caractère; 
ne doit pas contenir deux ‘.’ consécutifs ; 
peut contenir ‘-’; - 
peut contenir des lettres et des chiffres. 
Cet exercice ne doit pas prendre en compte le cas ou il y a plusieurs erreurs.  
Réalisez également le programme de test qui renvoie le type d’erreur sous forme de chaine de 
caractères. 
"""



#. Fonction full_name
def full_name(str_arg: str) -> str:
    """Met le nom en majuscule et le prénom avec la première lettre en majuscule."""
    parts = str_arg.strip().split()
    if len(parts) != 2:
        return str_arg
    nom, prenom = parts
    return f"{nom.upper()} {prenom.capitalize()}"




#2. Fonction is_mail (avec toutes les regles)
def is_mail(str_arg: str) -> (int, int):
    """Vérifie la validité d'une adresse mail simplifiée."""
    import string
    if '@' not in str_arg:
        return (0, 2)  # Il manque l'@
    corps, sep, domaine = str_arg.partition('@')
    # Vérification du corps
    if (not corps or
        corps[0] == '.' or corps[-1] == '.' or
        '..' in corps or
        not all(c in string.ascii_letters + string.digits + '-_.' for c in corps)):
        return (0, 1)
    # Vérification du domaine
    if '.' not in domaine:
        return (0, 4)  # Il manque le .
    if (domaine[0] == '.' or domaine[-1] == '.' or
        '..' in domaine or
        not all(c in string.ascii_letters + string.digits + '-.' for c in domaine)):
        return (0, 3)
    return (1, 0)




#PROGRAMME DE TEST QUI AFFICHE LE TYPE D'ERREUR
def test_is_mail(mail):
    code, err = is_mail(mail)
    if code == 1:
        print("SUCCES : mail valide")
    elif err == 1:
        print("ECHEC : le corps n'est pas valide")
    elif err == 2:
        print("ECHEC : il manque le @")
    elif err == 3:
        print("ECHEC : le domaine n'est pas valide")
    elif err == 4:
        print("ECHEC : il manque le .")
    else:
        print("ECHEC : erreur inconnue")

# Exemples de tests
# test_is_mail('bisgambiglia_paul@univ-corse.fr')         # SUCCES
# test_is_mail('bisgambiglia_paulOuniv-corse.fr')         # ECHEC : il manque le @
# test_is_mail('bisgambiglia_paul@univ-corsePOINTfr')     # ECHEC : il manque le .
# test_is_mail('@univ-corse.fr')                          # ECHEC : le corps n'est pas valide
# test_is_mail('bisgambiglia..paul@univ-corse.fr')        # ECHEC : le corps n'est pas valide
# test_is_mail('bisgambiglia_paul@.univ-corse.fr')        # ECHEC : le domaine n'est pas valide