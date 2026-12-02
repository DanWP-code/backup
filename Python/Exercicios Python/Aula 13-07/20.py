saldo = float(input("Digite o saldo da conta: "))
saque = float(input("Digite o valor de saque: "))

if saldo >= saque:
    print(f"Saque feito.\n Saldo atual: {saldo-saque} ")
else:
    print("Saldo insuficiente")