import sys

sys.setrecursionlimit(200000)


# --- PROBLEMA 1: FIBONACCI ---
def fibonacci_iterativo(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_recursivo(n, contador=None):
    if contador is not None:
        contador[0] += 1
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursivo(n - 1, contador) + fibonacci_recursivo(n - 2, contador)


# --- PROBLEMA 2: BUSCA BINÁRIA ---
def busca_binaria_iterativa(arr, chave):
    inicio, fim = 0, len(arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        if arr[meio] == chave:
            return meio
        elif arr[meio] < chave:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1


def busca_binaria_recursiva(arr, inicio, fim, chave, contador=None):
    if contador is not None:
        contador[0] += 1
    if inicio > fim:
        return -1
    meio = (inicio + fim) // 2
    if arr[meio] == chave:
        return meio
    elif arr[meio] < chave:
        return busca_binaria_recursiva(arr, meio + 1, fim, chave, contador)
    else:
        return busca_binaria_recursiva(arr, inicio, meio - 1, chave, contador)
