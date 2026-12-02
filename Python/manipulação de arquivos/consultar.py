def consultar():
    print("\n===== CONSULTAR ROUPA =====")
    busca=input("Digite a marca: ")
    encontrada=False
    try:#inicia o bloco de tratamento de erros
        with open("roupas.txt","r") as arquivo:#tente abrir o arquivo roupas.txt
            for linha in arquivo:#procurar todas as linhas
                marca,tamanho=linha.strip().split(";")#limpa coisas a mais nas escritas
                if marca.lower()==busca.lower():# compara o arquivo e a busca
                    print("Marca:",marca)
                    print("Tamanho:",tamanho)
                    encontrada=True
    except FileNotFoundError:
        print("Local não encontrado!")
        return
    if encontrada==False:
        print("Roupa não encontrada.")
        
consultar()