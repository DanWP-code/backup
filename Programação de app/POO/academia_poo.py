class AlunoAcademia:
    def __init__(self, nome, idade, peso):
        self.nome = nome; self.idade = idade
        self.peso = peso; self.academia = "SENAI FIT"
        
    def treinar(self, tipo):
        self.tipo = tipo
        if self.tipo == "cardio":
            print(f"O aluno {self.nome} está treinando cardio.")
        elif self.tipo == "musculacao":
            print(f"O aluno {self.nome} está treinando msuculação.")

aluno1 = AlunoAcademia("Jorge", 17, 70)
x = input("cardio ou musculacao: ")
print(f"Aluno 1: {aluno1.nome} - {aluno1.academia}"); aluno1.treinar(x)
aluno2 = AlunoAcademia("Matheus", 20, 85)
y = input("cardio ou musculacao: ")
print(f"Aluno 2: {aluno2.nome} - {aluno2.academia}"); aluno2.treinar(y)
