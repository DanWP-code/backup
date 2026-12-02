usuario_cadastrado = input("===============login===============\nDigite o usuario: ")
senha_cadastrada = input("Digite a senha: ")

if usuario_cadastrado == "admin":
    if senha_cadastrada == "1234":
        print("Bem-vindo")
    elif senha_cadastrada != "1234":
        print("Senha incorreta")    
    elif senha_cadastrada != "1234" and usuario_cadastrado != "admin":
        print("Usuario e senha incorretos")
else:
    print("Usuario incorreto")        