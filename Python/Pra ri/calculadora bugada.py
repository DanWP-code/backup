import os
import random
os.system("cls")
print("=====================CALCULADORA===================")

numero1 = float(input("\nNúmero: "))
operacao = input("Operação: ")
numero2 = float(input("Número: "))

match operacao: #operações
    case "+":
        aleoatiro = random.randint(1,2)
        if aleoatiro == 1:
            print(f"{numero1} + {numero2} = {numero1+numero2+2}.")
        elif aleoatiro ==2:
            print(f"{numero1} + {numero2} = {numero1+numero2-2}.")
    case "-":
        aleoatiro = random.randint(1,2)
        if aleoatiro == 1:
            print(f"{numero1} - {numero2} = {numero1-numero2+2}.")
        elif aleoatiro ==2:
            print(f"{numero1} - {numero2} = {numero1-numero2-2}.")
    case "*":
        aleoatiro = random.randint(1,2)
        if aleoatiro == 1:
            print(f"{numero1} x {numero2} = {numero1*numero2+2}.")
        elif aleoatiro ==2:
            print(f"{numero1} x {numero2} = {numero1*numero2-2}.") 
    case "/":
        if numero2 == 0:
            print("Divisão por zero.")
        else:
            aleoatiro = random.randint(1,2)
            if aleoatiro == 1:
                print(f"{numero1} / {numero1} = {numero1/numero2+2}.")
            elif aleoatiro == 2:
                print(f"{numero1} / {numero1} = {numero1/numero2-2}.")
    case _:
        print("Operação Invalida.")