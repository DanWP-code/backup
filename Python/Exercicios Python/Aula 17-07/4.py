import os
os.system("cls")

for _ in range (1,11):
    consumo = float(input(f"Digite a temperatura da maquina {_}: "))
    if consumo <=70:
        print("Normal.")
    elif consumo >70 and consumo <=90:
        print("Atenção.")
    elif consumo >90:
        print("Parada obrigatória.")