def listar_menu_usuario():
    print("===== LISTA LOJAS =====")
    try:
        with open("lojas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma loja no sistema.")
        for posicao,linha in enumerate(linhas,start=1):
            nome_loja,jogo_principal,tipo_item=linha.strip().split("|")
            print(posicao,"-",nome_loja,"-",jogo_principal,"-",tipo_item)
    except FileNotFoundError:
        print("Arquivo inexistente.")

def consultar_menu_usuario():
    print("===== CONSULTAR LOJAS =====")
    busca=input("Digite a loja: ")
    encontrada=False
    try:
        with open("lojas.txt","r") as arquivo:
            for linha in arquivo:
                nome_loja,jogo_principal,tipo_item=linha.strip().split("|")
                if nome_loja.lower()==busca.lower():
                    print(f"Loja:{nome_loja}")
                    print(f"Jogo:{jogo_principal}")
                    print(f"Item:{tipo_item}")
                    encontrada=True
    except FileNotFoundError:
        print("Local não encontrado!")
        return
    if encontrada==False:
        print("Não achou.")


def comprar():
    print("===== LISTA LOJAS =====")
    try:
        with open("lojas.txt","r") as arquivo:
            linhas=arquivo.readlines()
        if len(linhas) == 0:
            print("Nenhuma loja no sistema.")
        for posicao,linha in enumerate(linhas,start=1):
            nome_loja,jogo_principal,tipo_item=linha.strip().split("|")
            print(nome_loja,"-",jogo_principal,"-",tipo_item)
            
    except FileNotFoundError:
        print("Arquivo inexistente.")            





def menu_usuario():
    while True:
        print("===== MENU USUARIO =====")
        print("1)Listar lojas\n2)Consultar lojas\n3)Comprar")
        chose = input("Escolha: ")
        match chose:
            case "1":
                listar_menu_usuario()
            case "2":
                consultar_menu_usuario()
            case "3":
                comprar()

menu_usuario()
