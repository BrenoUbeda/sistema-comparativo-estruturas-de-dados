import os
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modulo_03 import busca_binaria, busca_sequencial, busca_sequencial_indexada


def executar_experimento():
    n = 10000
    dados = list(range(n))

    tamanho_bloco = 100
    tabela_indexada = [(dados[i], i) for i in range(0, n, tamanho_bloco)]

    cenarios = [
        ("Melhor Caso", dados[0]),
        ("Caso Médio", dados[n // 2]),
        ("Pior Caso", -1),
    ]

    print("\n=== EXPERIMENTO MÓDULO 3: BUSCA (N = 10.000) ===")
    print(
        f"{'Algoritmo':<22} | {'Cenário':<12} | {'Comparações':<12} | {'Tempo (µs)':<12}"
    )
    print("-" * 65)

    for nome_cenario, chave in cenarios:
        # Sequencial
        t0 = time.perf_counter()
        idx, comp_seq = busca_sequencial(dados, chave)
        t_seq = (time.perf_counter() - t0) * 1e6

        # Binária
        t0 = time.perf_counter()
        idx, comp_bin = busca_binaria(dados, chave)
        t_bin = (time.perf_counter() - t0) * 1e6

        # Indexada
        t0 = time.perf_counter()
        idx, comp_idx = busca_sequencial_indexada(
            dados, tabela_indexada, tamanho_bloco, chave
        )
        t_idx = (time.perf_counter() - t0) * 1e6

        print(
            f"{'Busca Sequencial':<22} | {nome_cenario:<12} | {comp_seq:<12} | {t_seq:<12.2f}"
        )
        print(
            f"{'Busca Binária':<22} | {nome_cenario:<12} | {comp_bin:<12} | {t_bin:<12.2f}"
        )
        print(
            f"{'Busca Indexada':<22} | {nome_cenario:<12} | {comp_idx:<12} | {t_idx:<12.2f}"
        )
        print("-" * 65)


if __name__ == "__main__":
    executar_experimento()
