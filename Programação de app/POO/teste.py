class ControleRemoto:
    def __init__(self, cor, altura):
        self.cor = cor
        self.altura = altura
    def Passar_Canal(self, botao):
        if botao == "+":
            print("Aumentar Canal")
controle = ControleRemoto("preto", "10cm")