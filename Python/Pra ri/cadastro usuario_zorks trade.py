import time
import os
def cadastros():
    os.system("cls")
    while True:
        print("======== 🎮 CADASTROS 🎮 ========")
        print("Você vai se cadastrar como usuario ou como loja?")
        print("Digite (U) para usuario ou digite (L) para loja")
        escolha = input("Escolha: ")

        if escolha.upper() == "U":
            os.system("cls")
            nickname = input("Insira nome de usuario: ")
            email = input("Insira email: ")
            senha = input("Insira senha: ")
            with open("usuarios.txt", "a")as arquivo:
                arquivo.write(f"{nickname} | {email} | {senha}\n")
                print("Cadastrando...")
                time.sleep(2)
                print("Usuario cadastrado ✅")
                time.sleep(3)
                break

        

        elif escolha.upper() == "L":
            os.system("cls")
            nome_loja = input("Insira nome da loja: ")
            jogo_principal = input("Insira jogo principal: ")
            itens_aceitos = ["moedas","itens","contas"]
            while True:
                tipo_item = input("Insira tipo de venda (moedas/itens/contas): ")
                if tipo_item in itens_aceitos:
                    with open("lojas.txt", "a")as arquivo:
                        arquivo.write(f"{nome_loja} | {jogo_principal} | {tipo_item}\n")
                        print("Cadastrando...")
                        time.sleep(2)
                        print("Loja cadastrada ✅")
                        time.sleep(3)
                        break
                else:
                    print("Cadastrando...")
                    time.sleep(2)
                    print("Opção de venda inválida ❌")
                    print("Digite um tipo válido")
                    time.sleep(3)
