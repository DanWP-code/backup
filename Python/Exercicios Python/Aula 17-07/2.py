import os
os.system("cls")

for _ in range (1,31):
    consumo = float(input(f"Digite o consumo do dia {_}: "))
    if consumo <=100:
        print("Consumo baixo")
    elif consumo >100 and consumo <=300:
        print("Consumo medio")
    elif consumo >300:
        print("Consumo alto")