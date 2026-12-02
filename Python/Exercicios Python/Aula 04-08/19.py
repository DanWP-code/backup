nomes = []
import os
escolha = 0

os.system("cls")

while escolha != 4:
    
    match escolha:
        case 0:
            print("================ESCOLHA==================")
            escolha2 = int(input("1)Adicionar nome\n2)Escrever nomes\n3)Excluir nomes\n4)Sair\nEscolha:"))
            if escolha2 == 1:
                escolha = 1
            elif escolha2 == 2:
                escolha = 2
            elif escolha2 == 3:
                escolha = 3
            elif escolha2 == 4:
                escolha = 4
            elif escolha2 != 1 or escolha2 != 2 or escolha2 != 3 or escolha2 != 4 or escolha2 == str:
                print("Comando invalido...")
                escolha = 0

            

        case 1:
            nomes.append(input("Digite o nome: "))
            opcao = input("Adicionar outro (s/n): ")
            if opcao == "n" or opcao == "N":
                escolha = 0
            

        case 2:
            print(nomes)
            escolha = 0

        case 3:
            
            lixeira = input("Informe o nome que deseja retirar: ")

            print(lixeira)

            if lixeira in nomes:
                nomes.remove(lixeira)

                opcao2 = input("Excluir outro (s/n): ")
                if opcao == "n" or opcao == "N":
                    escolha = 0
              
            else:
                print("Error")

import time
os.system("cls")
print("Saindo")
time.sleep(1)
os.system("cls")
print("Saindo.")
time.sleep(1)
os.system("cls")
print("Saindo..")
time.sleep(1)
os.system("cls")
print("Saindo...")