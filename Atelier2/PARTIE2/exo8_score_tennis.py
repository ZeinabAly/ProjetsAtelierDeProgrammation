""" 
Exercice 8 - Gestion de score de tennis  
On cherche à développer une petite application permettant d'incrémenter en direct les scores 
des tennismen.  
1. Répertorier dans un document les règles du tennis concernant l'évolution du score. On 
prendra en compte le tie break. 
2. Présenter plusieurs cas d'utilisation : comment gagne-t-on un jeu? un set? un match? 
3. Proposer un algorithme en langage naturel qui effectue les vérifications et les 
modifications lorsqu'un joueur marque un point. On précisera les éventuelles structures 
de données utilisées. 
4. Implémenter le programme. Chaque point marqué fera l'objet d'un log textuel.

"""


# Scores possibles pour un jeu normal
SCORES = [0, 15, 30, 40]

def init_match():
    return {
        "points": [0, 0],   # points du jeu en cours
        "jeux": [0, 0],     # jeux du set en cours
        "sets": [0, 0],     # sets gagnés
        "tie_break": False,
        "tie_points": [0, 0],
        "logs": []
    }

def log_action(match, message):
    match["logs"].append(message)
    print(message)

def point_normal(match, joueur):
    adv = 1 - joueur
    p = match["points"]
    # Cas égalité
    if p[0] == 40 and p[1] == 40:
        if "AV" not in p:
            p[joueur] = "AV"
            p[adv] = 40
            log_action(match, f"Avantage joueur {joueur+1}")
        elif p[joueur] == "AV":
            jeu_gagne(match, joueur)
        else:
            p[0] = 40
            p[1] = 40
            log_action(match, "Retour à égalité")
    elif p[joueur] == 40:
        jeu_gagne(match, joueur)
    else:
        idx = SCORES.index(p[joueur])
        p[joueur] = SCORES[idx+1]
        log_action(match, f"Point pour joueur {joueur+1}: {p}")

def jeu_gagne(match, joueur):
    match["jeux"][joueur] += 1
    match["points"] = [0, 0]
    log_action(match, f"Jeu pour joueur {joueur+1}: {match['jeux']}")
    # Vérifier set ou tie-break
    if match["jeux"][joueur] >= 6 and match["jeux"][joueur] - match["jeux"][1-joueur] >= 2:
        set_gagne(match, joueur)
    elif match["jeux"][0] == 6 and match["jeux"][1] == 6:
        match["tie_break"] = True
        log_action(match, "Début du tie-break !")

def set_gagne(match, joueur):
    match["sets"][joueur] += 1
    match["jeux"] = [0, 0]
    log_action(match, f"Set pour joueur {joueur+1}: {match['sets']}")


def point_tie_break(match, joueur):
    match["tie_points"][joueur] += 1
    log_action(match, f"Tie-break: {match['tie_points']}")
    jp, ja = match["tie_points"]
    if (jp >= 7 or ja >= 7) and abs(jp - ja) >= 2:
        set_gagne(match, joueur)
        match["tie_break"] = False
        match["tie_points"] = [0, 0]

def point_marque(match, joueur):
    if match["tie_break"]:
        point_tie_break(match, joueur)
    else:
        point_normal(match, joueur)

# Exemple d'utilisation
match = init_match()
point_marque(match, 0)  # joueur 1 marque
point_marque(match, 1)  # joueur 2 marque
# ... continue à appeler point_marque(match, 0) ou point_marque(match, 1) pour simuler le match

# Afficher les logs à la fin
print("\n--- LOGS ---")
for log in match["logs"]:
    print(log)