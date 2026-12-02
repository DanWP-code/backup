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


print("=== CARROS CADASTRADOS ===")

for i, carro in enumerate(carros):
    print(i, "-", carro["marca"], carro["modelo"], carro["ano"])


codigo = int(input("\nDigite o código do carro que deseja excluir: "))


if codigo >= 0 and codigo < len(carros):

    carros.pop(codigo)

    print("\nCarro excluído com sucesso!")

else:

    print("\nCódigo inválido.")


print("\n=== CARROS APÓS A EXCLUSÃO ===")

for i, carro in enumerate(carros):
    print(i, "-", carro["marca"], carro["modelo"], carro["ano"])