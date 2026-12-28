import sys

n_minimo: int = sys.maxsize
n_maximo: int = -sys.maxsize - 1
numeros: list[int] = []

while True:
    marcador = input("Ingrese un número entero o 'done' para finalizar: ")

    if marcador == 'done':
        break

    try:
        int_marcador: int = int(marcador)
        numeros.append(int_marcador)
    except:
        print("Invalid input")
        continue

for numero in numeros:
    if n_maximo < numero:
        n_maximo = numero

    if n_minimo > numero:
        n_minimo = numero

print("Maximum is", n_maximo)
print("Minimum is", n_minimo)
