carros = [
    {
        "marca": "Fiat",
        "modelo": "Argo",
        "ano": 2023
    },
    {
        "marca": "Volkswagen",
        "modelo": "Polo",
        "ano": 2022
    },
    {
        "marca": "Chevrolet",
        "modelo": "Onix",
        "ano": 2024
    }
]

print("LISTA DE CARROS")

for carro in carros:
    print("----------------------")
    print("Marca:", carro["marca"])
    print("Modelo:", carro["modelo"])
    print("Ano:", carro["ano"])

for i, carro in enumerate(carros):

    print("----------------")
    print("Código:", i)
    print("Marca:", carro["marca"])
    print("Modelo:", carro["modelo"])
    print("Ano:", carro["ano"])