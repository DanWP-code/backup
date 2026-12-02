import os
os.system("cls")

for _ in range (1,11):
    idade = int(input("Digite sua idade: "))
    quantia_livros = int(input("Digite a quantidade de livros: "))

    if idade < 18:
        if quantia_livros > 2:
            print("Empréstimo recusado.")
        elif quantia_livros <=2:
            print("Empréstimo realizado")
    elif idade >= 18:
        if quantia_livros >5:
            print("Empréstimo recusado.")
        elif quantia_livros <=5:
            print("Empréstimo realizado.")
    
