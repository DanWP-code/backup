nota1 = float(input("Digite uma nota: "))
nota2 = float(input("Digite uma nota: "))

print((nota1+nota2)/2)

if (nota1+nota2)/2>=7:
    print("Aprovado")
elif (nota1+nota2)/2>=5 and (nota1+nota2)/2<=6.9:
    print("Recuperação")
elif (nota1+nota2)/2<5:
    print("Reprovado")