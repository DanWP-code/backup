import os
carro = 0
onibus = 0
bicicleta = 0

for _ in range(1,21):
    os.system("cls")
    print("===============VEICULOS===============")
    print(f"Pessoa {_}")
    print("1)Carro\n2)Ônibus\n3)Bicicleta\n")
    pessoas = int(input("Escolha: "))

    if pessoas == 1:
        carro = carro + 1
    elif pessoas == 2:
        onibus = onibus + 1
    elif pessoas == 3:
        bicicleta = bicicleta + 1
print(f"{carro} pessoa(as) utilizam carro\n{onibus} pessoa(as) utilizam onibus\n{bicicleta} pessoa(as) utilizam bicicleta\n")
        