import os
os.system("cls")

for _ in range (1,11):
    compra = float(input("Digite o valor de compra: "))
    if compra >500:
        print(f"Valor final: {compra-(compra*0.15)}.")
    elif compra >=200 and compra <=500:
        print(f"Valor final: {compra-(compra*0.10)}.")
    elif compra <200:
        print(f"Valor final: {compra}")