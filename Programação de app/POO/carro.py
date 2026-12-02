class Construtor:
    def __init__(self, modelo, cor):
        self.modelo = modelo; self.cor = cor; self.ligado = False

    def ligar(self, ligado):
        self.ligado = ligado
        if self.ligado == True:
            print("Está acelerando!")
        else:
            print("Esta com erro: Ligue o carro primeiro!")

carro1 = Construtor("uno", "preto")
print(f"O carro 1 - Modelo: {carro1.modelo} - Cor: {carro1.cor} "); carro1.ligar(False)