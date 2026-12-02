biblioteca = []
import os
os.system("cls")

def cadastrar():
    os.system("cls")
    nome = input("Dgite o nome do livro: ")
    genero = input("Digite o gênero: ")
    n_paginas = int(input("Digite o número de paginas: "))
    ano_publicacao = int(input("Digite o ano de publicação: "))
    
    livro = {
        "nome": nome,
        "gênero": genero,
        "número de paginas": n_paginas,
        "ano de publicação": ano_publicacao
            }
    biblioteca.append(livro)


def listar():
    os.system("cls")
    if len(biblioteca) == 0:
        print("Nenhum livro cadastrado.")

    else:
        for _, livro in enumerate(biblioteca):
            print(f"{_} - {livro["nome"]}")
    
        
def consultar():
    os.system("cls")
    for _, livro in enumerate(biblioteca):
        print(f"{_} - {livro["nome"]}")
    consulta = input("Nome do livro: ")

     
    for livro in biblioteca:
        if consulta == livro["nome"]:
            print(livro)
        else:
            print("Livro não encontrado.")


def alterar():
    os.system("cls")
    for _, livro in enumerate(biblioteca):
        print(f"{_} - {livro["nome"]}")
    consulta2 = int(input("Nome do livro que deseja alterar: "))
         
    if consulta2 >= 0 and consulta2 < len(biblioteca):

        biblioteca[consulta2]["nome"] = input("Novo nome: ")

        print("Nome alterado")
    else:
        print("Erro")


def excluir():
    os.system("cls")
    for _, livro in enumerate(biblioteca):
        print(f"{_} - {livro["nome"]}")

    excluir = int(input("Código de livro a excluir: "))
    if excluir >=0 and excluir <len(biblioteca):
        del biblioteca[excluir]
        print("Livro removido")
    else:
        print("Erro")

while True:
    print("===========BIBLIOTECA==========")
    print("1)Cadastrar livro\n2)Listar livros\n3)Consultar\n4)Alterar\n5)Excluir\n0)Sair")
    opcao = int(input("Opção: "))

    if opcao == 1:
        cadastrar()

    elif opcao == 2:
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
        print("Opção invalida.")

print("Saindo...")          