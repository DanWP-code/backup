class CarteiraPontos:
    def _init_(self, cliente):
        self.cliente = cliente
        self.pontos = 0

    def ganhar_pontos(self, qtd):
        self.pontos += qtd
        print(f"{self.cliente} ganhou {qtd} pontos. Total acumulado: {self.pontos}.")

    def resgatar_premio(self, custo):
        if custo <= self.pontos:
            self.pontos -= custo
            print(f"Resgate aprovado para {self.cliente}! Pontos restantes: {self.pontos}.")
        else:
            print("Pontos insuficientes para este prêmio!")


carteira_ana = CarteiraPontos("Ana")
carteira_bruno = CarteiraPontos("Bruno")

carteira_ana.ganhar_pontos(500)
carteira_bruno.ganhar_pontos(300)

carteira_ana.resgatar_premio(200)
carteira_bruno.resgatar_premio(400)

print(f"Pontos finais de {carteira_ana.cliente}: {carteira_ana.pontos}")
print(f"Pontos finais de {carteira_bruno.cliente}: {carteira_bruno.pontos}")