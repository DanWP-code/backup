import os

lula = 0
bolsonaro = 0
zorkinhas = 0
francisco = 0

for _ in range(1,6):
    os.system("cls")
    print("=====================URNA=====================")
    voto = (input("13)Lula\n22)Bolsonaro\n67)Zorkinhas\n77)Francisco\nDigite seu voto: "))
    
    if voto == "13":
        lula = lula + 1
    elif voto == "22":
        bolsonaro = bolsonaro + 1
    elif voto == "67":
       zorkinhas = zorkinhas + 1
    elif voto == "77":
        francisco = francisco + 1
os.system("cls")
print("============================VOTOS=================================")
print(f"Lula: {lula}\nBolsonaro: {bolsonaro}\nZorkinhas: {zorkinhas}\nFrancisco: {francisco}")

if lula>bolsonaro and lula>zorkinhas and lula>francisco:
    print("Lula venceu.")
elif bolsonaro>lula and bolsonaro>zorkinhas and bolsonaro>francisco:
    print("Bolsonaro venceu.")
elif zorkinhas>lula and zorkinhas>bolsonaro and zorkinhas>francisco:
    print("Zorkinhas venceu.")
elif francisco>lula and francisco>zorkinhas and francisco>bolsonaro:
    print("Francisco venceu.")