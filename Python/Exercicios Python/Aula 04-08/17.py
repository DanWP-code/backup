notas = []
for _ in range(5):
    nota = float(input("Digite a nota: "))
    notas.append(nota)
    notas.sort()

print(f"Média: {sum(notas)/len(notas)}")
print(f"Maior nota: {notas[4]}")
print(f"Menor nota: {notas[0]}")