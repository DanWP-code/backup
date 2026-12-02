class Lampada:
    def __init__(self, comodo):
        self.comodo = comodo; self.acesa =False
    def apertar_interrupitor(self, acesa):
        self.acesa = acesa
        if self.acesa == False:
            self.acesa = True
            print(f"A lâmpada de {self.comodo} acendeu")
        else:
            self.acesa = False
            print(f"A lâmpada de {self.comodo} apagou")
sala = Lampada("sala")
print(f"O comodo {sala.comodo}"); sala.apertar_interrupitor(False)
print(f"O comodo {sala.comodo}"); sala.apertar_interrupitor(True)
quarto = Lampada("quarto")
print(f"O comodo {quarto.comodo}"); quarto.apertar_interrupitor(False)