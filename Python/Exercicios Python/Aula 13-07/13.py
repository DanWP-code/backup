numero1 = float(input("Digite um número: "))
numero2 = float(input("Digite um número: "))
numero3 = float(input("Digite um número: "))

if numero1 > numero2 and numero1 > numero3:
    print(f"{numero1} é maior")
elif numero2 > numero1 and numero2 > numero3:
    print(f"{numero2} é maior")
elif numero3 > numero1 and numero3 > numero2:
    print(f"{numero3} é maior")
elif numero1 == numero2 and numero2 == numero3:
    print("Iguais")