print("=====================CALCULADORA===================")

numero1 = float(input("\nNúmero: "))
operacao = input("Operação: ")
numero2 = float(input("Número: "))

match operacao: #operações
            case "+":
                print(f"{numero1} + {numero2} = {numero1+numero2}.")
            case "-":
                print(f"{numero1} - {numero2} = {numero1-numero2}.")
            case "*":
                print(f"{numero1} * {numero2} = {numero1*numero2}.")
            case "/":
                 if numero2 == 0:
                  print("Divisão por zero.")
                 else:
                  print(f"{numero1} / {numero1} = {numero1/numero2}.")
            case _:
                print("Operação Invalida.")