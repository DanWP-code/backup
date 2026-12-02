saldo = float(input("Digite o saldo da conta: "))

if saldo > 0:
    print("Com saldo positivo")
elif saldo == 0:
    print("Conta zerada")
elif saldo < 0:
    print("Saldo negativo")