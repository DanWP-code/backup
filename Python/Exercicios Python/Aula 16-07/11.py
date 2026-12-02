presente = 0
falta = 0

for _ in range(1,11):
    aluno = input("Aluno presente: ")
    if aluno == "S":
        presente =presente+1
    elif aluno == "N":
        falta = falta+1
print(f"{presente} aluno(os) presentes.\n{falta} aluno(os ausentes.")