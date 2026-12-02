cidades = ["Joinville","Blumenau","Curitiba","Bom retiro","Florianópolis"]
print("Lista original:")
print(cidades)
'''Adiciona em qualquer posição'''
cidades.insert(2,"lages")
'''o primeiro número é a posição'''
'''o segundo é o valor'''
nova = input("Digite a nova cidade: ")
cidades[1] = nova
print("\nlista atualizada: ")
print(cidades)