class Cubo:
    def __init__(self, nome_comprador, tipo):
        self.nome_comprador = nome_comprador
        self.tipo = tipo

    def get_tipo(self):
        return self.tipo

    def set_tipo(self, novo_tipo):
        if 2 <= novo_tipo <= 12:
            self.__tipo = novo_tipo
            return True
        else:
            print("Erro. As medidas devem ser entre 2x2 e 12x12.")
        return False


lista_cubo = []
cubos_validos = [
    "2x2",
    "3x3",
    "4x4",
    "5x5",
    "6x6",
    "7x7",
    "8x8",
    "9x9",
    "10x10",
    "11x11",
    "12x12",
]

while True:
    print("========== Rubik² ==========")
    print("\n1 - Cadastrar\n2 - Listar\n3 - Atualizar\n4 - Excluir\n0 - Sair")
    opcao = input("Digite sua opção: ")

    if opcao == "1":
        print("Cadastro de comprador")
        nome = input("Digite seu nome: ")
        while True:
            
            print("Cubos em estoque:")
            print(cubos_validos)
            tipo = input("Digite um dos cubos em estoque: ")

            if tipo in cubos_validos:
                novo_comprador = Cubo(nome, tipo)
                lista_cubo.append(novo_comprador)
                break
            else:
                print("Digite um valor em estoque.")

    elif opcao == "2":
        for comprador in lista_cubo:
            print(f"Comprador: {comprador.nome_comprador} | Tipo: {comprador.get_tipo()}")

    elif opcao == "3":
        busca = input("Nome do comprador: ")
        for comprador in lista_cubo:
            if comprador.nome_comprador.lower() == busca.lower():
                novo_tipo = input("Novo tipo: ")

                if comprador.set_tipo(novo_tipo):
                    print("Tipo atualizado!")
    
    elif opcao == "4":
        busca = input("Comprador para excluir: ")
        for comprador in lista_cubo:
            if comprador.nome_comprador.lower() == busca.lower():
                lista_cubo.remove(comprador)
                print("Comprador removido!")
                break
    elif opcao == "0":
        break
print("Obrigado pela preferencia!")

print(" ====== Rubik² =======")

print("    +---+---+---+")
print("   /   /   /   /|")
print("  /   /   /   / |")
print(" +---+---+---+  |")
print(" |   |   |   |  |")
print(" +---+---+---+  |")
print(" |   |   |   |  |")
print(" +---+---+---+  |")
print(" |   |   |   | / ")
print(" +---+---+---+/ ")