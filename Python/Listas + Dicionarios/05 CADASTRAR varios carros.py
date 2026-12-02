carros = []

while True:

    marca = input("Marca: ")
    modelo = input("Modelo: ")
    ano = input("Ano: ")

    carro = {
        "marca": marca,
        "modelo": modelo,
        "ano": ano
    }

    carros.append(carro)

    continuar = input("Cadastrar outro? S/N: ")

    if continuar.upper() == "N":
        break
print("\nCadastros Realizados\n")
for carro in carros:
    print(carro["marca"])
    print(carro["modelo"])
    print(carro["ano"])
    print()