def logar():
    print("\n===== LOGIN =====")
   
    with open("usuarios.txt", "r") as arquivo:
        usuarios = arquivo.read().splitlines()
    nome = input("Digite o nome de usuario: ")
    if nome in usuarios:
        print("acesso liberado")
    else:
        print("Erro")

logar()