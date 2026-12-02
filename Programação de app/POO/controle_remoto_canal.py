class ControleRemoto:
    def __init__(self, cor, altura, profundidade, largura):
        self.cor = cor; self.altura = altura
    def passar_canal(self, botao):
        if botao == "+":
            print("Aumentar o canal")
        elif botao == "-":
            print("Diminuir o canal")

#self = caracteristica

controle_remoto = ControleRemoto("preto", "10cm", "2cm", "2cm")
x = input("Digite a escolha: ")
controle_remoto.passar_canal(x)