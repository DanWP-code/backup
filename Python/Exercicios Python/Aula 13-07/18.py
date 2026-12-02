print("=====================LOGIN===================")

usuario = input("Digite o login: ")
senha = input("Digite a senha: ")

        #validar o login
if usuario == "admin":
            if senha == "1234":
                print("Bem-vindo.")
            elif senha != "1234":
                print("Senha incorreta.")
elif usuario != "admin":
            if senha != "1234":
                print("Nome e usuario incorretos.")
elif usuario != "admin" and senha == "1234":
       print("Nome de usuario incorreto")
