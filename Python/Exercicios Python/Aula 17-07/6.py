import os
os.system("cls")
gasto_100 = 0
soma = 0
for _ in range(1,6):
    valor = float(input(f"Digite o valor gasto no dia {_}: "))
    if valor > 100:
        gasto_100 = gasto_100 + 1
    soma = valor + soma
print(f"O valor total no mes: {soma}\n{gasto_100} foram maiores que R$100")



