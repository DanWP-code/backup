print("===================protocolo=======================")
sensor = int(input("\n1)\n2)\n3)\n4)\n\nDigite o sensor: "))

match sensor:
    case 1:
        print("temp")
    case 2:
            print("umidade")
    case 3:
            print("pressão")
    case 4:
            print("CO2")