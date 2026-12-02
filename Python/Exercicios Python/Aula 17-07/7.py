import os

pontos = 0

for _ in range(1,11):
    os.system("cls")
    print("===================PONTUAÇÕES=========================")
    pontuacao = input("V)vitória\nE)Empate\nD)Derrota\nPontuação: ")

    if pontuacao == "V":
        pontos = pontos + 3
    elif pontuacao == "E":
        pontos = pontos + 1

print(f"Pontuação total: {pontos}")