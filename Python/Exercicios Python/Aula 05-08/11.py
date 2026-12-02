precos = []

for _ in range(5):
    precos.append(int(input("Digite o preço de um carro: ")))
    precos.sort(reverse=True)

print(precos)