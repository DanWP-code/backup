semaforo = int(input("=====================semáforo================\n1)Verde\n2)Amarelo\n3)Vermelho\n\nDigite a cor: "))
match semaforo:
    case 1:
        print("Siga")
        pass
    case 2:
        print("Atenção")  
        pass  
    case 3:
        print("Pare")
        pass
    case _:
        print("Erro...")
        pass