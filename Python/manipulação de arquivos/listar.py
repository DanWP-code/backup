def listar():
    print("\n===== LISTAR ROUPA =====")
    try:
        with open("roupas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma roupa cadastrada.")
        for posicao,linha in enumerate(linhas,start=1):
            marca,tamanho=linha.strip().split(";")
            print(posicao,"-",marca,"-",tamanho)
    except FileNotFoundError:
        print("Nenhuma roupa cadastrada.")
        
listar()