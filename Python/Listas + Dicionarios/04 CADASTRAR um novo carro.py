carros = []#Criamos a lista

#Recebemos os dados
marca = input("Marca: ")
modelo = input("Modelo: ")
ano = input("Ano: ")

#Criamos o dicionário
carro = {
    "marca": marca,
    "modelo": modelo,
    "ano": ano
}
#colocamos na lista
carros.append(carro)

print("Carro cadastrado!")