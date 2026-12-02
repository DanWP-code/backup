for _ in range(1,6):
    temperatura = float(input("Digite um atemperatura (°C): "))
    if temperatura < 10:
        print("Muito frio")
    elif temperatura >= 10 and temperatura <= 25:
        print("Temperatura agradavel.")
    elif temperatura >25:
        print("Calor.")
    