import os
os.system("cls")

#Menu de escolha entre calculadora, alexa, login e sair
print("=====================MENU===================")

escolha = int(input("\n1)Calculadora\n2)Alexa\n3)Login\n0)Sair\n\nEscolha: "))

match escolha:
    case 1:#Caso 1 executa calculadora
        os.system("cls")
        print("=====================CALCULADORA===================")

        numero1 = float(input("\nNúmero: "))
        operacao = input("Operação: ")
        numero2 = float(input("Número: "))

        os.system("cls")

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

        

    case 2:#Executa a alexa
        os.system("cls")
        print("=====================ALEXA===================")

        escolha_alexa = (input("\n1)Luzes\n2)Ar\n3)Cortina\n4)PC\n\nDigite o comando para a alexa: "))

        os.system("cls")

        match escolha_alexa: #comandos
            case "alexa luzes":
                print("Ligando as luzes.")
            case "alexa ar":
                print("Ligando ar-condicionado.")
            case "alexa cortina":
                print("Abrindo cortinas.")
            case "alexa PC":
                print("Ligando computador, abrindo discord, spotify e steam. Bem-vindo de volta.")
            case _:
                print("Comando desconhecido.")

    case 3:#executa o login. Usuario = DanoneWP e senha = dan123
        os.system("cls")
        print("=====================LOGIN===================")

        usuario = input("Digite o login: ")
        senha = input("Digite a senha: ")

        os.system("cls")

        #validar o login
        if usuario == "DanoneWP":
            if senha == "dan123":
                print("Bem-vindo DanoneWP.")
            elif senha != "dan123":
                print("Senha incorreta.")
        elif usuario != "DanoeWP":
            if senha != "dan123":
                print("Nome e usuario incorretos.")

    case 0:#sai do menu instantaneamente
        print("Saindo...")

    case _:
        print("Erro...")
