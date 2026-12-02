adivinhe = int(58)
numero = int(input("=========Adivinhe=======\nDigite um número: "))
while numero!=adivinhe:
    numero = int(input("=========Adivinhe=======\nDigite um número: "))
    if numero > adivinhe:
       print("Menor")

    if numero < adivinhe:
        print("Maior")

