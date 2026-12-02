import os
from random import randint
os.system("cls")
aleatorio = randint(1,100)

print("=====================ADIVINHE O NÚMERO===========================")

numero = float(input("Digite um número: "))

os.system("cls")

while numero != aleatorio:
	
	numero = float(input("Digite um número: "))

	os.system("cls")
	
	if numero > aleatorio:
		print("Menor") 
	
	elif numero < aleatorio:
		print("Maior\r")

		
print("Acertou!")