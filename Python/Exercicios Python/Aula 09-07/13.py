print("==============turno==============")
turno = (input("\nM)\nT)\nN)\n\nDigite o turno: "))
match turno:
    case "M":
        print("Manhã")
    case "T":
            print("Tarde")
    case "N":
            print("Noite")