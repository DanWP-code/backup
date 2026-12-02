class Cliente:
    def __init__(self, nome, email, plano):
        self.nome = nome; self.email = email
        self.lista_planos = ["basic", "premium"]
        self.plano = plano

    def mudar_plano(self, novo_plano):
        if novo_plano in self.lista_planos:
            self.plano = novo_plano
        else:
            print("Plano inválido")
cliente = Cliente("Lira", "lira@gmail.com", "basic")
print(f"Plano inicial: {cliente.plano}")

cliente.mudar_plano("premium")
print(f"Plano atual: {cliente.plano}")