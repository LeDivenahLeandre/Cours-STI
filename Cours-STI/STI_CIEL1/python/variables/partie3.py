#Echangement de valeurs avec une variable intermédiaire

capteur_a = 18.2
capteur_b = 24.7

#on stocke notre valeur de a pour l'appliquer à b plus tard
#echangeur = capteur_a

#capteur_a = capteur_b
#capteur_b = echangeur


#Echangement de valeurs traditionnel :

capteur_a, capteur_b = capteur_b, capteur_a

print("Capteur A : ", capteur_a, "Capteur B : ", capteur_b)
