import tkinter as tk
import os
os.system("cls")

def conta():
    numero1 = entrada1.get()
    numero2 = entrada2.get()
    operacao = entradaO.get()
    resultado = 0

    if operacao == "+":
        resultado == numero1 + numero2
    elif operacao == "-":
        resultado == numero1 - numero2

janela = tk.Tk()
janela.title("Aaaaaaaaa")
janela.geometry("400x650")

titulo = tk.Label(janela, text="Digite um número:", font=("Arial", 10))
titulo.pack(pady=20)

entrada1 = tk.Entry(janela, font=("Arial", 14))
entrada1.pack(pady=15)

titulo_operacao = tk.Label(janela, text="Digite uma operação:", font=("Arial", 10))
titulo_operacao.pack(pady=20)

entrada2 = tk.Entry(janela, font=("Arial", 14))
entrada2.pack(pady=15)

titulo = tk.Label(janela, text="Digite um número:", font=("Arial", 10))
titulo.pack(pady=20)

entradaO = tk.Entry(janela, font=("Arial", 14))
entradaO.pack(pady=15)

botao = tk.Button(janela, text="Resultado", font=("Arial", 10))

janela.mainloop()