""" 
Exercice 6 - Agencement d’objets dans deux vitrines 
On dispose de deux vitrines contenant chacune nbEmplacements emplacements (un entier), et 
on a lObjets objets (une liste d’entiers), à afficher dans celles-ci. Pour des raisons esthétiques, 
chaque vitrine ne peut pas contenir deux objets (entiers) identiques. On cherche à savoir s'il 
existe une configuration (un couple ou une liste de deux listes d’entiers) qui permet d'afficher
tous les objets en vitrine et qui respecte cette contrainte. Ecrivez un programme qui permet de 
répondre à cette question en renvoyant le couple (ou la liste) des deux listes d’entiers à placer 
dans chacune des deux vitrines. 
Exemple : pour les entrées nbEmplacement = 4 et lObjets = [1,2,2,3,4,5,5], il existe au moins 
une solution qui est ([1,2,3,5], [2,4,5]).
"""


def disposition_vitrine(nbEmplacements: int, lObjets: list) -> list:
    vitrine1 = []
    vitrine2 = []

    for objet in lObjets:
        # Essayer vitrine1
        if objet not in vitrine1 and len(vitrine1) < nbEmplacements:
            vitrine1.append(objet)
        # Sinon essayer vitrine2
        elif objet not in vitrine2 and len(vitrine2) < nbEmplacements:
            vitrine2.append(objet)
    
        else:
            if len(vitrine1) == nbEmplacements and len(vitrine2) < nbEmplacements:
                for v1_obj in vitrine1:
                    if v1_obj not in vitrine2:
                        vitrine2.append(v1_obj)
                        vitrine1.remove(v1_obj)
                        vitrine1.append(objet)
                    break
            elif len(vitrine2) == nbEmplacements and len(vitrine1) < nbEmplacements:
                for v2_obj in vitrine1:
                    if v2_obj not in vitrine1:
                        vitrine1.append(v2_obj)
                        vitrine2.remove(v2_obj)
                        vitrine2.append(objet)
                    break
            else:
                return "Il n'existe pas de solution possible."

    return [vitrine1, vitrine2]


if __name__ == "__main__":

    # Exemple d'utilisation
    print(disposition_vitrine(4, [1,2,2,3,4,5,5]))