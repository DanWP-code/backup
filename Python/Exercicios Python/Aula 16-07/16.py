prioritario = 0

for _ in range(1,11):
    cliente = int(input("Digite a idade do cliente: "))
    if cliente >=60:
        prioritario = prioritario + 1

print(f"{prioritario} cliente(s) são prioridade.\n{10-prioritario} cliente(s) não são prioritarios")