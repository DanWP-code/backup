import os
os.system("cls")
tentativas = 0

for _ in range(1,6):
    senha = input("Digite a senha: ")
    if senha != "1234":
        print("Erro, tente novamente.\n")
        tentativas = tentativas+1
        if tentativas == 5:
            print("Acesso negado.")
            exit()

    elif senha == "1234":
        print("Acesso liberado.")
        exit()
    
