frutas = ["Maçã","Banana","Uva"]
'''remove utilizando indice.
Só que diferente do del...
Ele devolve o elemento removido.
Armazena em uma variável'''
lixeira = input("Qual elemento deseja excluir: ")

if lixeira == "Maçã":
    frutas.pop(0)
elif lixeira == "Banana":
    frutas.pop(1)
elif lixeira == "Uva":
    frutas.pop(2)

print(f"Lixeira: {lixeira}")
print(f"Frutas: {frutas}")