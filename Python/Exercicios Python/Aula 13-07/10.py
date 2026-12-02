valor_compra = float(input("Digite o valor de compra: "))

if valor_compra>200:
    print(f"Valor original: {valor_compra}\nDesconto: 10%\nNovo valor: {valor_compra*0.10}")
else:
    print(f"Valor a pagar: {valor_compra}")