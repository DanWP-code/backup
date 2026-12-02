temperatura = float(input("Digite uma temperatura (°C): "))

if temperatura < 10:
    print("Muito frio")
elif temperatura >= 10 and temperatura <= 30:
    print("Temperatura agradável")
elif temperatura > 30:
    print("Muito quente")

