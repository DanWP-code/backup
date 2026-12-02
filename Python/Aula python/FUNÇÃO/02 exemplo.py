import os

def limpar_tela():
    os.system("cls")

def cadastrar():
    print("Cadastrar")

def listar():
    print("Listar")

def consultar():
    print("Consultar")

def alterar():
    print("Alterar")

def excluir():
    pass

limpar_tela()

while True:
    print('=====================CADASTRO===========================')
    print("1)cadastrar\n2)Listar\n3)Consultar\n4)Alterar\n5)Excluir\n0)Sair")
    opcao = int(input("Opção: "))

    if opcao == 1:
        cadastrar()

    elif opcao ==2:
        listar()

    elif opcao == 3:
        consultar()

    elif opcao == 4:
        alterar()

    elif opcao == 5:
        excluir()

    elif opcao == 0:
        break

    else:
        print("Código invalido.")
print("Saindo")