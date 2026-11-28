import os
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modulo_04 import (
    busca_binaria_iterativa,
    busca_binaria_recursiva,
    fibonacci_iterativo,
    fibonacci_recursivo,
)


def executar_experimento():
    print("\n=== EXPERIMENTO MÓDULO 4: RECURSÃO VS ITERAÇÃO ===")

    # Teste 1: Fibonacci (N = 30)
    n_fib = 30
    contador_fib = [0]

    t0 = time.perf_counter()
    _ = fibonacci_iterativo(n_fib)
    t_it = (time.perf_counter() - t0) * 1e3

    t0 = time.perf_counter()
    _ = fibonacci_recursivo(n_fib, contador_fib)
    t_rec = (time.perf_counter() - t0) * 1e3

    print(f"\n1. Fibonacci (N = {n_fib})")
    print(f" - Iterativo: {t_it:.4f} ms | Chamadas: 0")
    print(f" - Recursivo: {t_rec:.4f} ms | Chamadas: {contador_fib[0]}")

    # Teste 2: Busca Binária (N = 100.000)
    dados = list(range(100000))
    chave = 99999
    contador_busca = [0]

    t0 = time.perf_counter()
    _ = busca_binaria_iterativa(dados, chave)
    t_it_b = (time.perf_counter() - t0) * 1e6

    t0 = time.perf_counter()
    _ = busca_binaria_recursiva(dados, 0, len(dados) - 1, chave, contador_busca)
    t_rec_b = (time.perf_counter() - t0) * 1e6

    print(f"\n2. Busca Binária (N = 100.000, Pior Caso)")
    print(f" - Iterativa: {t_it_b:.2f} µs | Chamadas: 0")
    print(f" - Recursiva: {t_rec_b:.2f} µs | Chamadas: {contador_busca[0]}")


if __name__ == "__main__":
    executar_experimento()
