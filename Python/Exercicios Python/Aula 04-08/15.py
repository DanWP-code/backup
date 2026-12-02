numeros = []
import time
for _ in range(10):
    numbers = float(input("Digite um numero: "))
    numeros.append(numbers)
    numeros.sort()

print(f"Quantidade de números: {len(numeros)}")
time.sleep(2)
print(f"Maior número: {max(numeros)}")
time.sleep(2)
print(f"Menor número: {min(numeros)}")