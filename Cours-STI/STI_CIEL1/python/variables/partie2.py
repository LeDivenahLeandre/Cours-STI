#exo 3

temp_c = float(input("Température en degrés : "))
temp_f = temp_c*9/5+32

print(temp_f)


#exo 4

temp_1 = float(input("Insérez la première température. "))
temp_2 = float(input("Insérez la deuxième température. "))
temp_3 = float(input("Insérez la troisième température. "))

moyenne = (temp_1 + temp_2 + temp_3)/3

print(f"Voici la moyenne de vos températures : {moyenne:.1f}")


#exo 5

duree = int(input("Inserez un temps en secondes ici : "))

hours = int(duree//3600)
min = int(duree%3600)//60
sec = int(duree%60)

print("Votre temps est de ", hours, "h", min, "mins", sec,"s")