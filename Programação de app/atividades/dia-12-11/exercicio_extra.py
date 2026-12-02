def cadastrar_aluno():
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    return nome, idade

def verificar_idade(idade):
    return idade >= 18

def exibir_resultado(nome, aprovado):
    if aprovado:
        print(f"{nome} está autorizado a realizar o cadastro.")
    else:
        print(f"{nome} não possui idade suficiente para realizar o cadastro.")

nome, idade = cadastrar_aluno()
aprovado = verificar_idade(idade)

print(f"Nome: {nome}")
print(f"Idade: {idade}")
exibir_resultado(nome, aprovado)