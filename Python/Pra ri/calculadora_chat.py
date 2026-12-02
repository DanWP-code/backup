import tkinter as tk

# Função para adicionar valores no visor
def adicionar(valor):
    visor.insert(tk.END, valor)

# Função para limpar o visor
def limpar():
    visor.delete(0, tk.END)

# Função para calcular
def calcular():
    try:
        resultado = eval(visor.get())
        limpar()
        visor.insert(0, resultado)
    except:
        limpar()
        visor.insert(0, "Erro")


# Janela principal
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")
janela.resizable(False, False)

# Visor
visor = tk.Entry(
    janela,
    font=("Arial", 24),
    justify="right"
)
visor.pack(fill="x", padx=10, pady=10, ipady=10)


# Botões
botoes = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

frame = tk.Frame(janela)
frame.pack(expand=True, fill="both", padx=10, pady=10)

for texto, linha, coluna in botoes:
    if texto == "=":
        comando = calcular
    else:
        comando = lambda valor=texto: adicionar(valor)

    botao = tk.Button(
        frame,
        text=texto,
        font=("Arial", 18),
        command=comando
    )
    botao.grid(
        row=linha,
        column=coluna,
        sticky="nsew",
        padx=3,
        pady=3
    )

# Botão limpar
botao_limpar = tk.Button(
    frame,
    text="C",
    font=("Arial", 18),
    command=limpar
)
botao_limpar.grid(
    row=5,
    column=0,
    columnspan=4,
    sticky="nsew",
    padx=3,
    pady=3
)

# Faz os botões ocuparem igualmente o espaço
for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(6):
    frame.rowconfigure(i, weight=1)

janela.mainloop()