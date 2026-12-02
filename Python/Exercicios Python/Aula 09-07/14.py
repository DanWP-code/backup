print("=================alexa==================")
comando = input("opções:\nar\nluz\ntv\ncortina\nDiga o comando: ")

match comando:
    case "alexa ar":
        print("Ligando ar-condgicionado.")
    case "alexa luz":
        print("Ligando luzes.")
    case "alexa tv":
        print("Ligando tv.")
    case "alexa cortina":
        print("Abrindo cortinas.")
    case _:
        print("Erro")
        
    