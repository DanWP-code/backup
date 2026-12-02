import os
os.system("cls")

nome_produto = input("Nome do produto: ")
preco_unitario = float(input("Preço unitário: "))
quantidade = int(input("Quantidade: "))
porcentagem_desconto = float(input("Porcentagem de desconto: "))
valor_em_dinheiro = float(input("Valor em dinheiro: "))

subtotal = (preco_unitario * quantidade)
valor_desconto = (subtotal * porcentagem_desconto / 100)
total_final = subtotal - valor_desconto
troco = valor_em_dinheiro - total_final

os.system("cls")

print("====== RECIBO ======")
print(f"Produto: {nome_produto}")
print(f"Subtotal: R$ {subtotal:.2f}".replace(".", ","))
print(f"Desconto: R$ {valor_desconto:.2f}".replace(".", ","))
print(f"Total: R$ {total_final:.2f}".replace(".", ","))
print(f"Troco: R$ {troco:.2f}".replace(".", ","))