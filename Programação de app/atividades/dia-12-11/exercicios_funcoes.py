def exibir_boas_vindas():
    print("======================")
    print("BEM-VINDO AO SISTEMA!")
    print("======================")

exibir_boas_vindas()



def saudar_usuario(nome):
    return print(f"Olá, {nome}! Seja bem-vindo ao sistema.")
nome = input("Nome: ")
saudar_usuario(nome)




def calcular_dobro(numero):
    dobro = numero * 2
    return print(f"Dobro: {dobro}")
numero = float(input("Numero: "))
calcular_dobro(numero)



def calcular_media(nota1, nota2):
    media = (nota1+nota2)/2
    return print(f"Media: {media}")
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
calcular_media(nota1, nota2)



def validar_peso(peso):
    if peso > 0:
        return print(True)
    else:
        return print(False)
peso = float(input("Peso: "))
validar_peso(peso)



def calcular_volume_total(series, carga):
    volume = series * carga
    return print(f"Volume total: {volume}")
series = int(input("Series: "))
carga = float(input("Carga: "))
calcular_volume_total(series, carga)

