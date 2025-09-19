#ENTRADA
a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

#PROCESSAMENTO
delta = b**2 - 4*a*c

#SAÍDA
print("o valor de delta é: ",delta)

if delta > 0:
    print("então a equação tem duas raízes reais")
elif delta == 0:
    print("então a equação tem uma raiz real")
else:
    print("então equação nao possui raízes reais") 