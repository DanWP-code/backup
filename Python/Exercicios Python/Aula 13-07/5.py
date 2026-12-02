numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite um número: "))

if numero1>numero2:
    print(f"{numero1} é maior que {numero2}")
elif numero2>numero1:
    print(f"{numero2} é maior que {numero1}")
else:
    print("São iguais")