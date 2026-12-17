#Partie 1
#Exo1
#%%
ask_number = float(input("Entrer votre nombre entier : "))

if ask_number % 2 == 0 :
    print("Votre nombre est pair.")
else :
    print("Votre nombre est impair")

    
#Exo2
#%%
ask_temp1 = int(input("Insérez votre première température"))
ask_temp2 = int(input("Insérez votre deuxième température"))
ask_temp3 = int(input("Insérez votre troisième température"))

if ask_temp1 >= ask_temp2 and ask_temp1 >= ask_temp3 :
    print("La température 1 est la plus élevée.")
elif ask_temp2 >= ask_temp1 and ask_temp2 >= ask_temp3 :
    print("La température 2 est la plus élevée. ")
else :
    print("La température 3 est la plus élevée")

#Partie 2
#Exo3
#%%
ask_temp = float(input("Quel est la température ? "))

if ask_temp <= 0 :
    print("Il gel ")

elif ask_temp <= 25 :
    print("Normal ")

elif ask_temp <= 35 :
    print("Il fait chaud")

else :
    print("Nous sommes en canicule")


#Exo4
#%%
ask_battery = int(input("Quel est le pourcentage de batterie ? "))

if ask_battery > 100 or ask_battery < 0 :
    print("Valeur invalide")

elif ask_battery >= 80 : 
    print("Batterie Pleine")

elif ask_battery >= 30 :
    print("Batterie Moyenne")

elif ask_battery >= 10 :
    print("Batterie Faible")

else :
    print("Batterie Critique")


#Partie 3
#Exo5
# %%
humid_room = int(input("Humidité de la salle : "))
temp_room = int(input("Température de la salle : "))

if temp_room >= 19 and temp_room <= 24 and humid_room >= 40 and humid_room <= 60 :
    print("Salle confortable")
elif temp_room < 19 or temp_room > 24 :
    print("Il y a un problème avec la température")
elif humid_room < 40 or humid_room > 60 :
    print("Il y a un problème avec l'humidité")
else : 
    print("Il y a un problème à la fois avec l'humidité et avec la température")


#Exo6
# %%
ask_yr = int(input("Insérez l'année : "))

if ask_yr % 400 == 0 :
    print("Année bissextile")

else :
    print("Votre année n'est pas bissextile") 
