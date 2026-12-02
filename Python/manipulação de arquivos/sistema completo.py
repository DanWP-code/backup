import os
os.system("cls")

def limpar():
    os.system("cls")

    
def cadastrar():
    while True:
        print("\n ==== CADASTRO DE ROUPAS ====")
        jogo = input("Digite a jogo: ")
        genero = input("Digite o genero: ")
        with open("roupas.txt","a")as arquivo:
            arquivo.write(f"{jogo};{genero}\n")

        print("Cadastro realizado!")
        continuar = input("Deseja cadastrar outra roupa? (s/n): ")
        if continuar.lower() !="s":
            break


def listar():
    print("\n===== LISTAR ROUPA =====")
    try:
        with open("roupas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada.")
        for posicao,linha in enumerate(linhas,start=1):
            jogo,genero=linha.strip().split(";")
            print(posicao,"-",jogo,"-",genero)
    except FileNotFoundError:
        print("Nenhuma roupa cadastrada.")


def consultar():
    print("\n===== CONSULTAR ROUPA =====")
    busca=input("Digite a jogo: ")
    encontrada=False
    try:#inicia o bloco de tratamento de erros
        with open("roupas.txt","r") as arquivo:#tente abrir o arquivo roupas.txt
            for linha in arquivo:#procurar todas as linhas
                jogo,genero=linha.strip().split(";")#limpa coisas a mais nas escritas
                if jogo.lower()==busca.lower():# compara o arquivo e a busca
                    print("jogo:",jogo)
                    print("genero:",genero)
                    encontrada=True
    except FileNotFoundError:
        print("Local não encontrado!")
        return
    if encontrada==False:
        print("Roupa não encontrada.")


def alterar():
    print("\n====== ALTERAR ROUPA ======")
    try:
        with open("roupas.txt","r") as arquivo:#abre arquivo
            linhas=arquivo.readlines()#le todas as linhas e armazena
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada!")
            return
        
        listar()

        posicao=int(input("Qual roupa deseja alterar: "))
        if posicao < 1 or posicao > len(linhas):
            print("Posição invalida")
            return
        nova_jogo=input("Nova jogo: ")
        novo_genero=input("Novo genero: ")
        linhas[posicao-1]=f"{nova_jogo};{novo_genero}\n"
        with open("roupas.txt","w") as arquivo:
            arquivo.writelines(linhas)
            print("Roupa alterada com sucesso!")
    except FileNotFoundError:
        print("Nada encontrado")
    except ValueError:
        print("Digite um valor valido na lista")


def excluir():
    print("\n====== EXCLUIR ROUPAS ======")
    try:
        with open("roupas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada.")
            return
        
        listar()
        
        posicao=int(input("Qual roupa deseja excluir: "))       
        if posicao <1 or posicao > len(linhas):
            print("Posição invalida.")
            return
        del linhas[posicao-1]
        with open("roupas.txt","w") as arquivo:
            linhas=arquivo.writelines(linhas)
        print("Roupa excluida com sucesso!")
    except FileNotFoundError:
        print("Arquivo nãoe contrado!")
    except ValueError:
        print("Digite um valor valido na lista")



while True:
    print("\n====== RENNER ========")
    print("1)CADASTRAR\n2)LISTAR\n3)CONSULTAR\n4)ALTERAR\n5)EXCLUIR\n0)SAIR")
    escolha = input("ESCOLHA: ")

    if escolha == "1":
        cadastrar()

    elif escolha == "2":
        listar()

    elif escolha == "3":
        consultar()

    elif escolha == "4":
        alterar()

    elif escolha == "5":
        excluir()

    elif escolha == "0":
        break

print("Saindo...")
