class ControleRemoto:
    def __init__(self, cor, altura, profundidade, largura):
        self.cor = cor
        self.altura = altura
        self.profundidade = profundidade
        self.largura = largura

#self = caracteristica

controle_remoto = ControleRemoto("preto", "10cm", "2cm", "2cm")
print(controle_remoto.cor)
