import os
os.system("cls")

for _ in range (1,16):
    entrega = float(input(f"Digite a distancia da entrega {_}: "))
    if entrega <=10:
        print("Entrega rapida.")
    elif entrega >10 and entrega <=50:
        print("Entrga normal.")
    elif entrega >50:
        print("Entrega especial.")