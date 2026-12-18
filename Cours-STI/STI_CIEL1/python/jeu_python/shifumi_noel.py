#Jeu shifumi en manches (joueur vs ordinateur)
#Le joueur choisit parmis 3 options
#(3 : bonhomme de neige, 1 : pere-noel, 2: renne)

#ORDRE DE PUISSANCE :
#pere-noel > bonhomme de neige
#bonhomme de neige > renne
#renne > pere-noel
#deux personnages identique donne une égalité


print("Bienvenue dans un shifumi version Noël, voici les règles")
print("Vous aller choisir un chiffre entre 1 et 3 pour choisir votre personnage")
print("1 pour le Père Noël, 2 pour le Renne et 3 pour le bonhomme de neige")
print("Le Père Noël bat le bonhomme de neige, le Renne bat le Père Noël, et le bonhomme de neige bat le Renne")
print("Il vous fait 3 points pour gagner !")

import random

plr_score = 0
comp_score = 0

while plr_score != 3 or comp_score != 3:

    comp_opt = random.randint(1, 3)

    plr_opt = int(input("Choisissez votre personnage, " \
    "entrer 1 pour choisir le Père Noël, 2 pour le Renne, et 3 pour le bonhomme de neige "))

    while 1 > plr_opt > 3:
        print("Choisissez un nombre entre 1 et 3 !")
        plr_opt = int(input("Choisissez votre personnage, " \
            "entrer 1 pour choisir le Père Noël, 2 pour le Renne, et 3 pour le bonhomme de neige"))

#-----------------

    if plr_opt == 1 and comp_opt == 3:
        print("Votre choix est le Père Noël")
        print("Celui de l'ordinateur est le bonhomme de neige")
        print("Le Père Noël fait fondre le bonhomme de neige, vous gagnez !")
        plr_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")

    elif plr_opt == 3 and comp_opt == 1:
        print("Votre choix est le bonhomme de neige")
        print("Celui de l'ordinateur est le Père Noël")
        print("Le Père Noël fait fondre le bonhomme de neige, l'ordinateur gagne !")
        comp_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")

    elif plr_opt == 2 and comp_opt == 1:
        print("Votre choix est le Renne")
        print("Celui de l'ordinateur est le Père Noël")
        print("Le Renne vole les cadeaux du Père Noël, vous gagnez !")
        plr_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")
    
    elif plr_opt == 1 and comp_opt == 2:
        print("Votre choix est le Père Noël")
        print("Celui de l'ordinateur est le Renne")
        print("Le Renne vole les cadeaux du Père Noël, l'ordinateur gagne !")
        comp_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")

    elif plr_opt == 3 and comp_opt == 2:
        print("Votre choix est le Bonhomme de neige")
        print("Celui de l'ordinateur est le Renne")
        print("Le bonhomme de neige recouvre le Renne de neige, vous gagnez !")
        plr_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")
        
    elif plr_opt == 2 and comp_opt == 3:
        print("Votre choix est le Renne")
        print("Celui de l'ordinateur est le Bonhomme de neige")
        print("Le bonhomme de neige recouvre le Renne de neige, l'ordinateur gagne !")
        comp_score += 1

        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")

    else :
        print("Egalité !")
        print(f"Score : Vous {plr_score} Ordinateur {comp_score}")

#-----------------

    