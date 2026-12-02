import os
import time

def limpar_tela():
    os.system("cls")

def cadastrar():
    print("\n========== CADASTRO ==========")
    marca = input("Digite a marca de roupa: ")
    tamanhos_validos = ["PP","P","M","G","GG"]
    while True:
        tamanho = input("Digite o tamanho (PP/P/M/G/GG): ").strip().upper()
        if tamanho in tamanhos_validos:
            break
        else:
            print("Tamanho inválido. Digit o tamanho (PP/P/M/G/GG)")
        

    with open("vestuario.txt","a") as arquivos:
        arquivos.write(f"{marca};{tamanho}\n")
    print("\n CADASTRANDO...")
    time.sleep(1.5)
    print("\n CADASTRO REALIZADO!✅")
    time.sleep(1)

def listar():
    print("\n========== LISTAR ==========")
    try:

        with open("vestuario.txt","r") as arquivos:
            linhas = arquivos.readlines()
        if len(linhas) == 0:
            print("NENHUM ITEM CADASTRADO ❌")
        else:
            for posicao,linhas in enumerate(linhas,start=1):
                marca,tamanho = linhas.strip().split(";")
                print(f"{posicao}-{marca}|{tamanho}")
    except FileNotFoundError:
        print("ARQUIVO NÃO ENCONTRADO ❌")
    input("\n Pressione qualquer tecla para voltar ao menu...")


while True:
    
    print("========== MENU ==========")
    print("1) - Cadastro\n2) - Listar\n0) - Sair")
    opcao = input("Informe a opção: ")

    match opcao:
        case "1":

            print("\nIniciando Cadastro...")
            time.sleep(0.8)
            limpar_tela()
            cadastrar()

        case "2":
            print("\nIniciando Lista...")
            time.sleep(0.8)
            listar()
            
        case "0":
            limpar_tela()
            print("\nSaindo do Sistema.")
            time.sleep(1)
            limpar_tela()
            print("\nSaindo do Sistema..")
            time.sleep(1)
            limpar_tela()
            print("\nSaindo do Sistema...")
            time.sleep(1)
            break

        case _:
            print("\nOpção Inválida!")
            time.sleep(1.5)