import random

def generar_500():
    numeros = []
    for _ in range(500):
        numeros.append(random.randint(0, 1000))
    return numeros

def procesar(lista):
    if not lista:
        print('Lista vacía')
        return

    s = 0
    n = 0
    for v in lista:
        s += v
        n += 1

    avg = s / n
    sorted_list = sorted(lista)
    if n % 2 == 0:
        med = (sorted_list[n//2 - 1] + sorted_list[n//2]) / 2
    else:
        med = sorted_list[n//2]
    print('Total:', s)
    print('Promedio:', round(avg, 2))
    print('Máximo:', max(lista))
    print('Mínimo:', min(lista))
    print('Mediana:', med)

# Programa principal
lista = generar_500()
procesar(lista)