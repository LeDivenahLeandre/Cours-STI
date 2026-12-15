#exo 3

temp_C = int(input("Température en degrés : "))
temp_F = temp_C*9/5+32

print(temp_F)


#exo 4

temp_1 = input("Insérez la première température. ")
temp_2 = input("Insérez la deuxième température. ")
temp_3 = input("Insérez la troisième température. ")

moyenne = (float(temp_1) + float(temp_2) + float(temp_3))/3

print(f"Voici la moyenne de vos températures : {moyenne:.1f}")


#exo 5

input_secs = int(input("Inserez un temps en secondes ici : "))

hours = int(input_secs//3600)
min = int(hours%60)
sec = int(min%60)

print("Votre temps est de ", hours, "h", min, "mins", sec,"s")