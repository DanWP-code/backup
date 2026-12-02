import os
os.system("cls")

def limpar():
    os.system("cls")

    
def cadastrar():
    print("\n ==== CADASTRO DE JOGOS ====")
    jogo = input("Digite a jogo: ")
    ano = input("Digite o ano de lançamento: ")
    generos_validos = ["multiplayer","puzzle","ação","aventura","rpg"]
    while True:

        genero = input("Digite o genero (multiplayer/puzzle/ação/aventura/rpg): ")
        if genero in generos_validos:
            with open("steam.txt","a")as arquivo:
                arquivo.write(f"{jogo};{genero};{ano}\n")
            print("Cadastro realizado!")
            break
        else:
            print("Genero inválido")


def listar():
    limpar()
    print("\n===== LISTAR JOGOS =====")
    try:
        with open("steam.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhum jogo cadastrada.")
        for posicao,linha in enumerate(linhas,start=1):
            jogo,genero,ano=linha.strip().split(";")
            print(posicao,"-",jogo,"-",genero,"-",ano)
    except FileNotFoundError:
        print("Nenhuma roupa cadastrada.")



def consultar():
    print("\n===== CONSULTAR JOGOS =====")
    busca=input("Digite a jogo: ")
    encontrada=False
    try:#inicia o bloco de tratamento de erros
        with open("steam.txt","r") as arquivo:#tente abrir o arquivo steam.txt
            for linha in arquivo:#procurar todas as linhas
                jogo,genero,ano=linha.strip().split(";")#limpa coisas a mais nas escritas
                if jogo.lower()==busca.lower():# compara o arquivo e a busca
                    limpar()
                    print("\n===== CONSULTAR JOGOS =====")
                    print("jogo:",jogo)
                    print("genero:",genero)
                    print("ano",ano)
                    encontrada=True
    except FileNotFoundError:
        print("Local não encontrado!")
        return
    if encontrada==False:
        print("Jogo não encontrado.")


def alterar():
    print("\n====== ALTERAR JOGO ======")
    try:
        with open("steam.txt","r") as arquivo:#abre arquivo
            linhas=arquivo.readlines()#le todas as linhas e armazena
        if len(linhas) == 0:
            print("Nenhum jogo cadastrado!")
            return
        
        listar()

        posicao=int(input("Qual jogo deseja alterar: "))
        if posicao < 1 or posicao > len(linhas):
            print("Posição invalida")
            return
        nova_jogo=input("Nova jogo: ")
        novo_genero=input("Novo genero: ")
        novo_ano=input("Novo ano: ")
        linhas[posicao-1]=f"{nova_jogo};{novo_genero};{novo_ano}\n"
        with open("steam.txt","w") as arquivo:
            arquivo.writelines(linhas)
            print("Jogo alterado com sucesso!")
    except FileNotFoundError:
        print("Nada encontrado")
    except ValueError:
        print("Digite um valor valido na lista")


def excluir():
    print("\n====== EXCLUIR JOGOS ======")
    try:
        with open("steam.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhum jogo cadastrado.")
            return
        
        listar()
        
        posicao=int(input("Qual jogo deseja excluir: "))       
        if posicao <1 or posicao > len(linhas):
            print("Posição invalida.")
            return
        del linhas[posicao-1]
        with open("steam.txt","w") as arquivo:
            linhas=arquivo.writelines(linhas)
        print("Jogo excluido com sucesso!")
    except FileNotFoundError:
        print("Arquivo não econtrado!")
    except ValueError:
        print("Digite um valor valido na lista")



while True:
    print("\n====== BIBLIOTECA STEAM ========")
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
