a = int(input("Premier nombre : "))
b = int(input("Second nombre : "))
print(a + b)

#On obtient 123 quand on additionne nos deux nombres, or selon python, ces nombres
#sont des chaines de caractères, on les concatène donc, ce ne sont pas des nombres, si on veut une addition mathématique,
#il fatu appliquer la fonction int()