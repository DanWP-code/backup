produtos = ["Batata","Maçã","PC","Monster","Coca"]

produto_retirado = input("Digite o produto: ")

if produto_retirado == "Batata":
    produtos.pop(0)
elif produto_retirado == "Maçã":
    produtos.pop(1)
elif produto_retirado == "PC":
    produtos.pop(2)
elif produto_retirado == "Monster":
    produtos.pop(3)
elif produto_retirado == "Coca":
    produtos.pop(4)

print(f"produto_retirado: {produto_retirado}")
print(f"produtos: {produtos}")