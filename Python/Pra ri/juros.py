def sem_capital():
    print(j/(i*t))

def sem_juros():
    print(c*i*t)

def sem_porcentagem():
    print( j/(c*t))
print("===== CALCULO DE JUROS ======")

escolha = input("Você deseja fazer juros simples ou compostos? (S/C): ")

if escolha == "S":
    j = float(input("Juros: "))
    c = float(input("Capital: "))
    i = float(input("Porcentagem: "))
    t = int(input("Tempo: "))

    if j == 0:
        sem_juros()

    elif c == 0:
        sem_capital()

    elif i == 0:
        sem_porcentagem()