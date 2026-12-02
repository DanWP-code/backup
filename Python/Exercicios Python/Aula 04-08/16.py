produtos = []
for _ in range(5):
    produto = (input("Digite o produto: "))
    produtos.append(produto)

pesquisa = input("Digite o produto da busca: ")

if  pesquisa in produtos :
    print("Produto encontrado.")
else:
    print("Produto não encontrado")