import os
import random
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modulo_02 import (
    Metricas,
    bubble_sort,
    heap_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    selection_sort,
)


def executar_experimento():
    tamanhos = [1000, 5000, 10000]
    algoritmos = [
        ("Bubble Sort", bubble_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Heap Sort", heap_sort),
    ]

    print("\n=== EXPERIMENTO MÓDULO 2: ORDENAÇÃO (CASO MÉDIO - ALEATÓRIO) ===")
    print(
        f"{'Algoritmo':<15} | {'N':<7} | {'Tempo (s)':<10} | {'Comparações':<12} | {'Trocas':<12}"
    )
    print("-" * 65)

    m = Metricas()
    for nome, alg in algoritmos:
        for n in tamanhos:
            dados = [random.randint(0, 100000) for _ in range(n)]
            m.reset()
            t0 = time.perf_counter()
            alg(dados, m)
            tf = time.perf_counter() - t0
            print(
                f"{nome:<15} | {n:<7} | {tf:<10.4f} | {m.comparacoes:<12} | {m.trocas:<12}"
            )


if __name__ == "__main__":
    executar_experimento()
