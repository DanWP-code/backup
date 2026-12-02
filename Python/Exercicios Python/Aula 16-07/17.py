for _ in range(1,8):
    combustivel = float(input("Digite a quantidade de combustível (litros): "))
    if combustivel >= 50:
        print(f"Carro N{_} Precisa verificar o veículo.")
    elif combustivel <50:
        print(f"Carro N{_} Estão com o consumo normal.")
