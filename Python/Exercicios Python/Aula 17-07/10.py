import os
os.system("cls")

valor_moto = 0
valor_carro = 0
valor_total = 0

for _ in range(1,6):
    tipo = input("C)Carro\nM)Moto\nDigite o tipo de veiculo: ")
    horas = int(input("Digite as horas: "))

    if tipo == "c":
        valor_carro = horas * 5
        valor_total = horas * 5
    elif tipo == "m":
        valor_moto = horas * 3
        valor_total = horas * 3

print("==============================TOTAL A PAGAR============================")
print(f"Carro: {valor_carro}\nMoto: {valor_moto}\nTotal: {valor_total}")
    