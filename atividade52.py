# Peça a quantidade q (q>0). Leia q inteiros e armazene em uma lista.
# Exiba: maior, menor, média com 2 casas, quantos pares e quantos ímpares.
# Ex.: [5, 2, 9, 2] → maior=9, menor=2, média=4.50, pares=2, ímpares=2.

quantia = int(input("digite a quantidade de numeros que deseja colocar: "))
numeros = []
for i in range (quantia):
    numero = int(input(f"digite o numero{i+1}: "))
    numeros.append(numero)
if i == quantia:
    print("quantidade desejada atingida")


maior = max(numeros)
menor = min(numeros)
media =sum(numeros) / quantia
pares = len([numero for numero in numeros  if numero % 2 == 0])
impares = quantia - pares
print(f"{numeros}, maior:{maior}, menor:{menor}, média:{media:.2f}, pares:{pares}, impares:{impares}.")