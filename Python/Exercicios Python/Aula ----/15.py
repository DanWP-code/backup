dicionario = {"nome": "Alejandro","cargo": "pedreiro", "salario": 5}
import time
for chave, valor in dicionario.items():
    print(chave, ":", valor)

time.sleep(3.5)

dicionario["salario"] = 10

for chave, valor in dicionario.items():
    print(chave, ":", valor)