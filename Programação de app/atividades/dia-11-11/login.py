print("====== LOGIN ======")
import os
nome = input("Nome do funcionário: ")
idade = int(input("Idade do funcionário: "))
cadastro_ativo = input("Possui cadastro ativo (s/n): ")
autorizacao_supervisor = input("Possui autorização do supervisor (s/n): ")

if idade >= 18:
    print("Usuario maior de idade.")

else:
    print("Usuário menor de idade")

if cadastro_ativo.lower() == "s":
    print("Possui cadastro ativo.")

else:
    print("Não possui cadastro.")

if autorizacao_supervisor.lower() == "s":
    print("Possui autorização.")
else:
    print("Não possui autorização do supervisor.")



if idade >=18 and cadastro_ativo == "s" and autorizacao_supervisor == "s":
    os.system("cls")
    print(f"Funcionário: {nome}")
