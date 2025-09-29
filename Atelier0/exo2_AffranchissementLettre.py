#OBJECTIF : DETERMINER LE MONTANT DE L'AFFRANCHISSEMENT POUR L'ENVOI D'UN COLIS

#METHODOLOGIE: DEMANDER LE POIDS ET LE TYPE DE LETTRE (verte, prioritatire, eco-pli) POUR DONNER LE PRIX

#CREER UNE LISTE POIDS
# poids = ("20g", "100g", "250g", "500g", "1kg", "5kg", "10kg", "15kg", "20kg", "30kg")

#CREER UNE LISTE TYPES DE LETTRE

#SI POIDS EST ... ET TYPE DE LETTRE EST ... AFFICHER ...


# 1- SANS GESTION DES COMPLEMENTS
print("Bonjour ! Veuillez donner quelques informations relatives à l'envoi de votre colis ")

# LES PARAMETRES AUTORISES (FACULTATIF)
typeAutorises = ("verte", "prioritaire", "ecopli")
poidsAutorises = (20, 100, 250, 500, 1000, 5000, 10000, 15000, 20000, 30000)

# DEMANDER ET VERIFIER LE TYPE
 
type = input("Quel est le type de lettre (verte, prioritaire, ecopli)? : ")
while type not in typeAutorises:
    print ("Je n'ai pas compris votre réponse ! ")
    type = input("Veuillez choisir parmi les types autorisés (verte, prioritaire, ecopli) : ")

# DEMANDER ET VERIFIER LE POIDS
poids = input("Donnez le poids exact (en gramme ) : ")

while not poids.isdigit() :
    poids = input("Veuillez donner un nombre positif non nul (en gramme ) : ")

poids = int(poids)


prix = 0
sticker_suivi = 0.5

##### LES CONDITIONS


if poids : 
    if type == "verte":
        if poids <= 20 :
            prix = 1.16
        elif poids <= 100: 
            prix = 2.32
        elif poids <= 250: 
            prix = 4.00
        elif poids <= 500: 
            prix = 6.00
        elif poids <= 1000: 
            prix = 7.50
        elif poids <= 3000: 
            prix = 10.50
        else: 
            print("Vous ne pouvez envoyer plus de 3Kg de colis ! ")

    elif type == "prioritaire" :
        if poids <= 20 :
            prix = 1.43
        elif poids <= 100: 
            prix = 2.86
        elif poids <= 250: 
            prix = 5.26
        elif poids <= 500: 
            prix = 7.89
        elif poids <= 3000: 
            prix = 11.44
        else: 
            print("Vous ne pouvez envoyer plus de 3Kg de colis ! ")

    elif type == "ecopli" :
        if poids <= 20 :
            prix = 1.14
        elif poids <= 100 : 
            prix = 2.28
        elif poids <= 250: 
            prix = 3.92
        else: 
            print("Vous ne pouvez envoyer plus de 250g de colis de type ecopli ! ")

###### DEMANDER SI APPLIQUER LE STICKER DE SUIVI

demander_option_suivi = input("Voulez-vous appliquer un sticker de suivi (O/N) ? ")

if demander_option_suivi.strip().upper() == "O":
    prix_total = prix + sticker_suivi
    print(f"Le prix de l'affranchissement de votre colis est {prix} + {sticker_suivi} = {prix_total} €")
else:
    print(f"Le prix de l'affranchissement de votre colis est : {prix} €")




####### CORRECTION CHATGPT

print("Bonjour ! Veuillez donner quelques informations relatives à l'envoi de votre colis ")

# Types et poids autorisés
types_autorises = ("verte", "prioritaire", "ecopli")

# Tableau des tarifs : {type: [(poids_max, prix), ...]}
tarifs = {
    "verte": [(20, 1.16), (100, 2.32), (250, 4.00), (500, 6.00), (1000, 7.50), (3000, 10.50)],
    "prioritaire": [(20, 1.43), (100, 2.86), (250, 5.26), (500, 7.89), (3000, 11.44)],
    "ecopli": [(20, 1.14), (100, 2.28), (250, 3.92)]
}
sticker_suivi = 0.5

# Demander et vérifier le type
type_lettre = input("Quel est le type de lettre (verte, prioritaire, ecopli) ? : ").strip().lower()
while type_lettre not in types_autorises:
    type_lettre = input("Type invalide. Choisissez (verte, prioritaire, ecopli) : ").strip().lower()

# Demander et vérifier le poids
poids = input("Donnez le poids exact (en gramme) : ")
while not poids.isdigit():
    poids = input("Veuillez entrer un nombre positif (en gramme) : ")
poids = int(poids)

# Trouver le prix
prix = None
for max_poids, tarif in tarifs[type_lettre]:
    if poids <= max_poids:
        prix = tarif
        break

if prix is None:
    print(f"Votre colis dépasse la limite autorisée pour le type '{type_lettre}'.")
else:
    # Option sticker suivi
    if input("Voulez-vous un sticker de suivi (O/N) ? ").strip().upper() == "O":
        prix += sticker_suivi
    print(f"Le prix de l'affranchissement est : {prix} €")
