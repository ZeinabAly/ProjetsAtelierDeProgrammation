
""" 
MON CODE AVANT CODE AVANT: PIERRE-PAPIER-CISEAUX
"""

import random

# ################# UTILISER UNE FONCTION POUR COMPARER LES REPONSES

def afficher_resultat(j1, j2, reponsej1, reponsej2):
    
    if reponsej1 == reponsej2:
        print(f"Vos réponses sont identiques : '{reponsej1}'")
        return "Egalité"
    elif reponsej1 in ("pierre", "ciseaux") and reponsej2 in ("pierre", "ciseaux") :
        #pierre remporte
        if reponsej1 == "pierre" and reponsej2 == "ciseaux" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur1 gagne"
        elif reponsej2 == "pierre" and reponsej1 == "ciseaux" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur2 gagne"

    elif reponsej1 in ("papier", "ciseaux") and reponsej2 in ("papier", "ciseaux"):
        #ciseaux remporte
        if reponsej1 == "ciseaux" and reponsej2 == "papier" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur1 gagne"
        
        elif reponsej1 == "papier" and reponsej2 == "ciseaux" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur2 gagne"

    elif reponsej1 in ("pierre", "papier") and reponsej2 in ("pierre", "papier"):
        #papier remporte
        if reponsej1 == "papier" and reponsej2 == "pierre" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur1 gagne"
        
        elif reponsej1 == "pierre" and reponsej2 == "papier" : 
            print(f"La réponse de {j1} est : {reponsej1} et celle de {j2} est : {reponsej2}")
            return "Joueur2 gagne"

    else:
        return 



####### FIN DE LA FONCTION QUI PERMET DE COMPARER LES REPONSES


####### FONCTION POUR AFFICHER LE GAGNANT
def afficher_gagnant():
    if jouer_avec_machine.strip().upper() == "O":
        if score_joueur1 == score_machine:
            print(f"Vous avez les mêmes points : {score_machine}, donc aucun gagnant")
        elif score_machine > score_joueur1: 
            print(f"La machine remporte avec un score de {score_machine}")
        else: 
            print(f"{joueur1} remporte avec un score de {score_joueur1}")
    else: 
        if score_joueur1 == score_joueur2:
            print(f"Vous avez les mêmes points : {score_joueur1}, donc aucun gagnant")
        elif score_joueur2 > score_joueur1: 
            print(f"{joueur2} remporte avec un score de {score_joueur2}")
        else: 
            print(f"{joueur1} remporte avec un score de {score_joueur1}")
            
####### FIN DES FONCTIONS


# CHOISIR L'ADVERSAIRE

# CHOISIR LA MACHINE- COMME ADVERSAIRE
jouer_avec_machine = input("Voulez-vous jouer contre l'ordinateur (Max 5 parties) O/N ? " ).strip().upper()

while True:
    # SI IL CHOSIT AUTRE CHOSE, INSISTER JUSQUA CHOIX CORRECT
    if jouer_avec_machine not in ("O", "N"):
        print("Je n'ai pas compris votre réponse")
        jouer_avec_machine = input("Voulez-vous jouer contre l'ordinateur (Max 5 parties) O/N ? " ).strip().upper()
    # SINON DEMANDER LE NOM DES JOUEURS
    else: 
        if jouer_avec_machine == "O":
            joueur1 = input("Quel est votre nom ? :  ")
            joueur2 = "Machine"
            print(f"Bienvenue {joueur1} le jeu va bientôt commencer contre la machine")
        else: 
            joueur1 = input("Donnez le nom du Joueur 1 : ")
            joueur2 = input("Quel le nom du joueur 2 : ")
            print(f"Bienvenue {joueur1} et {joueur2} le jeu va bientôt commencer")
        break

##################################################################""


# COMMNENCER LE JEU 
choix_possibles = ("pierre", "papier", "ciseaux")
score_joueur1 = 0
score_joueur2 = 0
score_machine = 0
nombre_partie = 1


while nombre_partie < 5:
    #DEMANDER LA REPONSE DU JOUEUR 1
    reponse_joueur1 = input(f"{joueur1} choisissez entre (pierre, papier, ciseaux) : ").strip().lower()

    #VERIFIER QUE CETTE REPONSE EST VRAIE
    while reponse_joueur1.strip().lower() not in choix_possibles:
        print("Je n'ai pas compris votre réponse. Veuillez reprendre ! ")
        reponse_joueur1 = input(f"Choisissez entre (pierre, papier, ciseaux) : ").strip().lower()

    #SI JOUER_AVEC_MACHINE = O, CHOSIR LA REPONSE DE LA MACHINE DE FACON ALEATOIRE

    if jouer_avec_machine.strip().upper() == "O":
        reponse_machine = random.choice(choix_possibles)

        # COMPARER LES REPONSES
        reponse = afficher_resultat(joueur1, "Machine", reponse_joueur1, reponse_machine)
        if reponse == "Egalité":
            score_joueur1 += 1
            score_machine += 1
            print(f"Score {joueur1} : {score_joueur1} , Score {joueur2} : {score_machine} \n")
        elif reponse == "Joueur1 gagne":
            score_joueur1 +=1
            print(f"{joueur1} remporte ! ")
            print(f"Score {joueur1} : {score_joueur1} , Score {joueur2} : {score_machine} \n")
        elif reponse == "Joueur2 gagne":
            score_machine +=1
            print(f"Machine remporte ! ")
            print(f"Score Machine : {score_machine} , Score {joueur1} : {score_joueur1} \n")
        

    #SINON, DEMANDER LA REPONSE DU JOUEUR 2
    else:
        reponse_joueur2 = input(f"{joueur2} choisissez entre (pierre, papier, ciseaux) : ").strip().lower()
        #FAIRE LA VERIFICATION
        while reponse_joueur2.strip().lower() not in choix_possibles:
            print("Je n'ai pas compris votre réponse. Veuillez reprendre ! ")
            reponse_joueur2 = input(f"Choisissez entre (pierre, papier, ciseaux) : ").strip().lower()

        # COMPARER LES REPONSES
        reponse = afficher_resultat(joueur1, joueur2, reponse_joueur1, reponse_joueur2)
        if reponse == "Egalité":
            score_joueur1 += 1
            score_joueur2 += 1
            print(f"Score {joueur1} : {score_joueur1} , Score {joueur2} : {score_joueur2} \n")
        elif reponse == "Joueur1 gagne":
            score_joueur1 +=1
            print(f"{joueur1} remporte ! ")
            print(f"Score {joueur1} : {score_joueur1} , Score {joueur2} : {score_joueur2} \n")
        elif reponse == "Joueur2 gagne":
            score_joueur2 +=1
            print(f"{joueur2} remporte ! ")
            print(f"Score {joueur2} : {score_joueur2} , Score {joueur1} : {score_joueur1} \n")

       
    
    #INCREMENTER LE NOMNBRE DE PARTIES
    nombre_partie += 1

    #DEMANDER SI IL VEUT CONTINUER LE JEU
    while nombre_partie < 5:
        arreter_jeu = input("Voulez-vous arrêter le jeu ('O/N') ? : ").strip().upper()
        if arreter_jeu == "O":
            nombre_partie = 5
        break

    if nombre_partie == 5 or arreter_jeu == "O":
        #AFFICHER LA GAGNANT
        afficher_gagnant()
        
