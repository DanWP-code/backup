nome= input("Nome: ")
peso= float(input("Peso: "))
altura= float(input("Altura (m): "))

imc= peso / (altura ** 2)

print(f"{nome}, seu IMC é {imc:.2f}")