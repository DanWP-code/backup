for _ in range(1,6):
    veiculo = float(input("Digite a velocidade do veiculo: "))
    if veiculo <= 80:
        print("Normal")
    elif veiculo > 80 :
        print("Multa.")