for _ in range(1,6):
    clientes = float(input("Digite a classificação do produto: "))
    if clientes == 9 or clientes == 10:
        print("Excelente")
    elif clientes == 7  or clientes == 8:
        print("Bom.")
    elif clientes < 7:
        print("Reprovado.")
    