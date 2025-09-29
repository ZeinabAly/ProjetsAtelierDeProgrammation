""" 
Exercice 9 - Evaluation d’un polynôme 
Rappel : un polynôme est une expression de la forme 𝑎𝑛𝑥𝑛 + 𝑎𝑛−1𝑥𝑛−1 + ⋯+ 𝑎1𝑥 + 𝑎0. 
1. On se place dans le cas d’un polynôme de degré 2 : 𝑎𝑥2+𝑏𝑥 + 𝑐 
Combien y a-t-il d’additions ? de multiplications ? 
2. Même question mais dans le cas d’un polynôme de degré n. 
3. Ecrire une fonction naïve qui évalue la valeur d’un polynôme. 
4. Montrer que 𝑎2𝑥2 +𝑎1𝑥 + 𝑎0 = (((𝑎2𝑥 +𝑎1)𝑥 + 𝑎0)). Cette forme est appelée 
forme de Horner. Combien d’additions et de multiplications sont réalisées ? 
Forme de Horner générale : 𝑎0 + 𝑥(𝑎1 + 𝑥(𝑎2 + ⋯+ 𝑥(𝑎𝑛−1 +𝑥𝑎𝑛)⋯)) 
5. Ecrire une fonction qui évalue le polynôme en s’appuyant sur la forme de Horner : on 
part de 𝑎𝑛, puis à chaque itération, on multiplie par x et on ajoute 𝑎𝑛−1. 

"""

""" 
1-  Polynôme de degré 2 : 
𝑎𝑥2+𝑏𝑥 + 𝑐

Additions : 2 (une pour ax^2, une pour le resultat + c)

Multiplications : 3 (une pour a * x^2, une pour b * x, une pour x * x)
2- Polynôme de degré n :
Additions : n (une pour chaque terme ajouté)
Multiplications : n(n + 1) / 2 si on calcule chaqque puissance de x séparement (naïf), ou n avec la méthode de Horner.

3. Fonction naïve d’évaluation d’un polynôme :
"""

def evaluer_polynome_naif(coeffs, x):
    # coeffs = [a0, a1, ..., an] pour a0 + a1*x + ... + an*x^n
    n = len(coeffs)
    resultat = 0
    for i in range(n):
        resultat += coeffs[i] * (x ** i)
    return resultat

# Exemple : évalue 2x^2 + 3x + 1 en x=2
print(evaluer_polynome_naif([1, 3, 2], 2))  # Résultat : 15


""" 
4. Forme de Horner :
𝑎2𝑥2 +𝑎1𝑥 + 𝑎0 = (((𝑎2𝑥 +𝑎1)𝑥 + 𝑎0))
Additions : 2
Multiplications : 2

Forme générale : 
𝑎0 + 𝑥(𝑎1 + 𝑥(𝑎2 + ⋯+ 𝑥(𝑎𝑛−1 +𝑥𝑎𝑛)⋯))

Additions : n
Multiplications : n

5. Fonction d’évaluation avec la forme de Horner :
"""

def evaluer_polynome_horner(coeffs, x):
    # coeffs = [a0, a1, ..., an] pour a0 + a1*x + ... + an*x^n
    resultat = coeffs[-1]
    for a in reversed(coeffs[:-1]):
        resultat = resultat * x + a
    return resultat

# Exemple : évalue 2x^2 + 3x + 1 en x=2
print(evaluer_polynome_horner([1, 3, 2], 2))  # Résultat : 15