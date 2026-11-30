import random

mots = ["python", "ordinateur", "terminal", "jardin", "etoile"]
mot = random.choice(mots)

propositions = []
erreurs = 0
maximum_erreurs = 6

while erreurs < maximum_erreurs:
    mot_cache = ""
    for lettre in mot:
        if lettre in propositions:
            mot_cache += lettre + " "
        else:
            mot_cache += "_ "

    print("Mot :", mot_cache)
    print("Erreurs :", "*" * erreurs)

    if "_" not in mot_cache:
        print("Gagné !")
        break

    lettre = input("Lettre : ").lower()

    if len(lettre) != 1 or not lettre.isalpha():
        print("Veuillez saisir une seule lettre.")
        continue

    if lettre in propositions:
        print("Vous avez déjà proposé cette lettre.")
        continue

    propositions.append(lettre)

    if lettre not in mot:
        erreurs += 1

if erreurs == maximum_erreurs:
    print("Mot :", " ".join(mot))
    print("Erreurs :", "*" * erreurs)
    print("Perdu ! Le mot était :", mot)