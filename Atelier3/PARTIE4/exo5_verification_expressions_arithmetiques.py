"""
EXERCICE 5 - Vérification d'expressions arithmétiques
"""

def ouvrante(car: str) -> bool:
    """Retourne True si le caractère est une parenthèse, un crochet ou une accolade ouvrante."""
    return car in "([{"

def fermante(car: str) -> bool:
    """Retourne True si le caractère est une parenthèse, un crochet ou une accolade fermante."""
    return car in ")]}"

def renverse(car: str) -> str:
    """
    Retourne la parenthèse ouvrante correspondante si le caractère est fermant.
    Sinon, renvoie le caractère lui-même.
    """
    correspondance = {')': '(', ']': '[', '}': '{'}
    return correspondance.get(car, car)

def operateur(car: str) -> bool:
    """Retourne True si le caractère est un opérateur arithmétique (+, -, *)."""
    return car in "+-*"

def nombre(car: str) -> bool:
    """Retourne True si le caractère est un chiffre (0-9)."""
    return car.isdigit()

def caractere_valide(car: str) -> bool:
    """
    Retourne True si le caractère peut apparaître dans une expression arithmétique.
    Valides : parenthèses, crochets, accolades, chiffres, opérateurs, espace.
    """
    return ouvrante(car) or fermante(car) or operateur(car) or nombre(car) or car == ' '

def verif_parenthese(expression: str) -> bool:
    """
    Vérifie si l'expression arithmétique est correcte :
    - ne contient que des caractères valides
    - toutes les parenthèses, crochets et accolades sont correctement équilibrés

    Args:
        expression (str): L'expression arithmétique à vérifier

    Returns:
        bool: True si l'expression est valide, False sinon
    """
    pile = []

    for car in expression:
        if not caractere_valide(car):
            return False  # caractère invalide

        if ouvrante(car):
            pile.append(car)
        elif fermante(car):
            if len(pile) == 0:
                return False  # fermante sans ouvrante
            if pile[-1] == renverse(car):
                pile.pop()
            else:
                return False  # mauvaise correspondance

    return len(pile) == 0  # True si pile vide à la fin

# ---------------------
# EXEMPLES D'UTILISATION
# ---------------------
if __name__ == "__main__":
    expressions = [
        "(3+2) * 6-1",
        "((3+2)*6-1",
        "(5+7]*12",
        "{[()]}",
        "{[(])}",
        "3 + [4 * (2-1)]"
    ]

    for expr in expressions:
        print(f"{expr} => {verif_parenthese(expr)}")
