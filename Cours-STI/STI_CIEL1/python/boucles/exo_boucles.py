#Partie 1
#Exo 1
#%%
print("Compte à rebours : ")

for i in range(10, -1, -1) :
    print(i)

print("Démarrage de la station")

#Exo 2
# %%
n_int_ex2 = int(input("Entrer votre nombre : "))

for i in range (1, 11):
    print(n_int_ex2, "x", i, "=", n_int_ex2*i)
    print(f"La multiplication de {n_int_ex2} par {i} donne {n_int_ex2*i}.")
        

#Exo 3
# %%
n_int_ex3 = int(input("Entrer votre nombre : "))
all_value = 0

for i in range (1, n_int_ex3 + 1) :
    all_value += i

print(all_value)
print(n_int_ex3 * (n_int_ex3 + 1) // 2)

#Partie 2
#Exo 4
# %%
humid_purcent = int(input("Entrer votre pourcentage d'humidité : "))

while humid_purcent < 0 or humid_purcent > 100 :
    print("Valeur invalide !")
    humid_purcent = int(input("Entrer votre pourcentage d'humidité : "))

#Autre possibilité : while 0 > humid_purcent > 100 :


#Exo 5
# %%
import random #Importation de notre librairie

chosen_numb = random.randint(1, 50)
print(chosen_numb)
guess = int(input("Devinez le nombre entre 1 et 50 : "))
count = 0

# !=  veut aussi dire  is not
while chosen_numb != guess :
    print("Ce n'était pas le bon nombre...")

    if guess > chosen_numb :
        print("Vise plus bas")
    else :
        print("Vise plus haut")

    guess = int(input("Devinez le nombre entre 1 et 50 : "))
    count += 1

print("Vous avez trouvez le bon nombre ! Cela vous a prit ", count, "tentatives...")


#Partie 3
#Exo 6
# %%
max_temp = None #None, permet de définir aucune valeur au départ
min_temp = None
all_temps = 0

for i in range (1, 6):
    temps = int(input(f"Température {i}"))

    if max_temp is None or temps > max_temp: #Bien mettre None en premier !
        max_temp = temps

    if min_temp is None or temps < min_temp:
        min_temp = temps

    all_temps += temps

print("La température la plus élévée est : ", max_temp)
print("La température la plus petite est : ", min_temp)
print("La moyenne est : ", all_temps/i)


#Exo 7
# %%
n_int_ex7 = int(input("Entrer votre nombre : "))

for diviseur in range(1, n_int_ex7 + 1):
    if n_int_ex7 % diviseur == 0:
        print(n_int_ex7, "/", diviseur, "=", n_int_ex7 / diviseur)
    


