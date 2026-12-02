alunos=[]
for i in range(5):
    alunos.append(input("Aluno: "))

for posicao,aluno in enumerate(alunos):
    print(posicao+1," - ",aluno)    