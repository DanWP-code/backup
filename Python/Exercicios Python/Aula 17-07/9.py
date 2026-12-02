import os
total_produtos = 0
total_defeituosos = 0
for _ in range(1,6):

    os.system("cls")

    produtos = int(input(f"Dia {_}:\nProdutos fabricados: "))
    defeituosos = int(input(f"Produtos com defeito: "))

    total_produtos = total_produtos + produtos
    total_defeituosos = total_defeituosos + defeituosos

os.system("cls")
print(f"Total produzido: {total_produtos}\nTotal defeituosos: {total_defeituosos}\nPorcentagem de defeituosos: {(defeituosos/produtos)*100}%")