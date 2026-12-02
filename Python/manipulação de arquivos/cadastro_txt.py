def cadastrar():
    while True:
        print("\n ==== CADASTRO DE ROUPAS ====")
        marca = input("Digite a marca: ")
        tamanho = input("Digite o tamanho: ")
        with open("roupas.txt","a")as arquivo:
            arquivo.write(f"{marca};{tamanho}\n")

        print("Cadastro realizado!")
        continuar = input("Deseja cadastrar outra roupa? (s/n): ")
        if continuar.lower() !="s":
            break

cadastrar()