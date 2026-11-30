import random

qui = ["Mon chat", "Le bus", "Un voisin", "Ma sœur", "Mon professeur"]
action = ["a mangé", "a caché", "a supprimé", "a perdu", "a renversé"]
quoi = ["mon ordinateur", "mes clés", "mon TD", "mon téléphone", "mon cahier"]

excuse = random.choice(qui) + " " + random.choice(action) + " " + random.choice(quoi)
print(excuse)