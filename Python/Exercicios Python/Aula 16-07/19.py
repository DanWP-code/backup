for _ in range(5):
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    if len(nome) >3 and idade > 15:
        print("Cadastro aprovado.")
        break
    else:
        print("Cadastro recusado.")
        break