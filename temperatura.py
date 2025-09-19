from os import system
system('cls')

temperatura = float(input("Qual á a temperatura atual? "))

if temperatura > 30:
    print("A sensação termica: está muito quente!")
elif temperatura >= 15:
    print("A sensação termica é de: temperatura agradavel.")
else:
    print("Sensação termica: está frio")
