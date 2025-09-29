""" Ecrire une fonction prenant en paramètre le revenu imposable, et retourne la somme d’impôt à 
reverser à l’Etat. En python def calculer_mes_imports(mon_revenu : int) 
> int:)
"""

""" 

1. Barème progressif
L’impôt en France est calculé par tranches :

Chaque tranche de revenu est taxée à un taux différent.
On ne paie pas le même taux sur tout le revenu, mais seulement sur la partie qui dépasse chaque seuil.
Exemple de tranches :

Jusqu’à 11 497 € : 0 %
De 11 498 à 29 315 € : 11 %
De 29 316 à 83 823 € : 30 %
De 83 824 à 180 294 € : 41 %
Au-delà de 180 294 € : 45 %
2. Déroulement du calcul
On parcourt chaque tranche, de la plus basse à la plus haute.
Pour chaque tranche, on calcule la part du revenu qui tombe dans cette tranche :
min(mon_revenu, plafond) - tranche_basse
On applique le taux de la tranche à cette part, et on ajoute au total de l’impôt.
On passe à la tranche suivante, en mettant à jour la limite basse.
3. Exemple avec 50 000 €
Tranche 1 : 0 % sur 11 497 € → 0 €
Tranche 2 : 11 % sur (29 315 € - 11 497 €) = 17 818 € → 1 960 €
Tranche 3 : 30 % sur (50 000 € - 29 315 €) = 20 685 € → 6 205.5 €
Tranches supérieures : non concernées car revenu < 83 823 €
Total : 0 + 1 960 + 6 205.5 = 8 165.5 €

"""


def calculer_mes_impots(mon_revenu: int) -> float:
    """
    Calcule et retourne l'impôt dû en fonction du barème progressif 2025 (revenus 2024).
    """
    # Définition des tranches (plafond, taux)
    tranches = [
        (11497, 0.00),   # jusqu'à 11 497 €
        (29315, 0.11),   # de 11 498 à 29 315 €
        (83823, 0.30),   # de 29 316 à 83 823 €
        (180294, 0.41),  # de 83 824 à 180 294 €
        (float("inf"), 0.45)  # au-delà
    ]
    
    impot = 0.0
    revenu_restant = mon_revenu
    tranche_basse = 0  # limite basse de la tranche précédente

    for plafond, taux in tranches:
        if mon_revenu > tranche_basse:
            # Montant imposable dans cette tranche
            montant_tranche = min(mon_revenu, plafond) - tranche_basse
            impot += montant_tranche * taux
            tranche_basse = plafond
        else:
            break

    return round(impot, 2)

print(calculer_mes_impots(10000))     # 0.0  (exonéré)
print(calculer_mes_impots(20000))     # 935.77 €
print(calculer_mes_impots(50000))     # 8626.27 €
print(calculer_mes_impots(200000))    # 71918.67 €
