import os
tentativas = 0
os.system("cls")

for _ in range(4):
   
    print("=====================LOGIN==========================")
    senha = input("Digite sua senha: ")
    if senha == "9876":
        print("Acesso realizado.")
        break
    elif senha != "9876":
        print("Senha errada, tente novamente\n")
        tentativas = tentativas + 1
        if tentativas >= 3:
            print("\nConta bloqueada!")
            break
    


