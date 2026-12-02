nomes = []
alfabetica = [] 
for i in range(5):
    nomes.append(input("Digite o nome: "))
    nomes.sort()

print(f"Ordem alfabética: {nomes}")
nomes.sort(reverse=True)
print(f"Ordem alfabética inversa: {nomes}")