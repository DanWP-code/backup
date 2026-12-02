def alterar():
    print("\n====== ALTERAR ROUPA ======")
    try:
        with open("roupas.txt","r") as arquivo:#abre arquivo
            linhas=arquivo.readlines()#le todas as linhas e armazena
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada!")
            return
        #listar()
        posicao=int(input("Qual roupa deseja alterar: "))
        if posicao < 1 or posicao > len(linhas):
            print("Posição invalida")
            return
        nova_marca=input("Nova marca: ")
        novo_tamanho=input("Novo tamanho: ")
        linhas[posicao-1]=f"{nova_marca};{novo_tamanho}\n"
        with open("roupas.txt","w") as arquivo:
            arquivo.writelines(linhas)
            print("Roupa alterada com sucesso!")
    except FileNotFoundError:
        print("Nada encontrado")
    except ValueError:
        print("Digite um valor valido na lista")

alterar()