def cadastrar():
    while True:
        print("====== STEAM ======")
        jogo = input("Nome do jogo: ")
        genero = input("Genero do jogo: ")
        ano = input("Ano de lançamento: ")
        with open("biblioteca_steam.txt","a")as arquivo:
            arquivo.write(f"{jogo} - {genero} - {ano}\n")
        print("Jogo adicionado a biblioteca!")
        contiuar = input("Adicionar mais um jogo (s/n): ")
        if contiuar.lower() !="s":
            break
cadastrar()