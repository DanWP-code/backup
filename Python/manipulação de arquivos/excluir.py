def excluir():
    print("\n====== EXCLUIR ROUPAS ======")
    try:
        with open("roupas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada.")
            return
        #listar()
        posicao=int(input("Qual roupa deseja excluir: "))       
        if posicao <1 or posicao > len(linhas):
            print("Posição invalida.")
            return
        del linhas[posicao-1]
        with open("roupas.txt","w") as arquivo:
            linhas=arquivo.writelines(linhas)
        print("Roupa excluida com sucesso!")
    except FileNotFoundError:
        print("Arquivo nãoe contrado!")
    except ValueError:
        print("Digite um valor valido na lista")