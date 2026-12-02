nota = float(input("Digite a nota (0 a 10): "))

if nota >= 9:
    print("Excelente")
elif nota < 9 and nota >= 7:
    print("Bom")
elif nota <7 and nota >=5:
    print("Regular")   
elif nota < 5:
    print("Reprovado")        