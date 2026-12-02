carros = [
    {
        "marca": "fiat",
        "modelo": "argo",
        "ano": 2023
    },
    {
        "marca": "Volkswagen",
        "modelo": "Polo",
        "ano": 2022
    },
    {
        "marca": "chevrolet",
        "modelo": "onix",
        "ano": 2024
    }
]

print("CONSULTA DE CARROS")
modelo = input("Digite o modelo: ")

for carro in carros:
#METODO LOWER = LETRAS MINUSCULAS
    if carro["modelo"].lower() == modelo.lower():
        print("Carro encontraro!")
        print(carro)