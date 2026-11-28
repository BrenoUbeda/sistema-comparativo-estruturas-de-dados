import os
import random
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from paradigmas import (
    lcs_pd,
    merge_sort,
    mochila_pd,
    selecao_atividades,
    troco_guloso,
    troco_pd,
)


def executar_experimento():
    print("=" * 95)
    print(
        "PROJETO A3 - EDAA | EXPERIMENTO CONTROLADO: MÓDULO 09 (PARADIGMAS DE ALGORITMOS)"
    )
    print("=" * 95)

    # 1. DIVISÃO E CONQUISTA: Merge Sort
    print("\n--- 1. Divisão e Conquista (Merge Sort) ---")
    print(
        f"{'Tamanho (N)':<15} | {'Tempo (ms)':<15} | {'Comparações':<15} | {'Teórico O(N log N)':<20}"
    )
    print("-" * 75)
    for n in [1000, 5000, 10000, 50000]:
        arr = random.sample(range(n * 5), n)
        _, comps, tempo_ms = merge_sort(arr)
        teorico = n * (len(bin(n)) - 2)
        print(f"{n:<15} | {tempo_ms:<15.2f} | {comps:<15} | ~{teorico:<20}")

    # 2. PROGRAMAÇÃO DINÂMICA: Mochila 0/1
    print("\n--- 2. Programação Dinâmica (Problema da Mochila 0/1) ---")
    pesos = [2, 3, 4, 5, 9]
    valores = [3, 4, 5, 8, 10]
    cap = 20
    val_max, itens, ops = mochila_pd(cap, pesos, valores)
    print(f"Capacidade: {cap} | Itens disponíveis: {len(pesos)}")
    print(
        f"Valor Máximo Obtido: {val_max} | Itens Escolhidos: {itens} | Operações: {ops}"
    )

    # 3. PROGRAMAÇÃO DINÂMICA: Maior Subsequência Comum (LCS)
    print("\n--- 3. Programação Dinâmica (LCS - Maior Subsequência Comum) ---")
    s1 = "ESTRUTURAS"
    s2 = "ALGORITMOS"
    subseq, tam_lcs, ops_lcs = lcs_pd(s1, s2)
    print(f"String 1: '{s1}' | String 2: '{s2}'")
    print(f"LCS: '{subseq}' (Comprimento: {tam_lcs}) | Comparações: {ops_lcs}")

    # 4. COMPARAÇÃO CRÍTICA: Guloso vs. Programação Dinâmica (Problema do Troco)
    print("\n--- 4. Comparação: Heurística Gulosa vs. Programação Dinâmica ---")
    print("Cenário A: Sistema Canônico (Real: 1, 5, 10, 25, 50) -> Troco = 63")
    moedas_a = [1, 5, 10, 25, 50]
    troco_a = 63
    qtd_g, esc_g, _ = troco_guloso(moedas_a, troco_a)
    qtd_pd, esc_pd, _ = troco_pd(moedas_a, troco_a)
    print(
        f"  > Guloso: {qtd_g} moedas {esc_g} (Ótimo? {'Sim' if qtd_g == qtd_pd else 'Não'})"
    )
    print(f"  > PD:     {qtd_pd} moedas {esc_pd} (Ótimo garantido)")

    print("\nCenário B: Sistema Não-Canônico (1, 3, 4) -> Troco = 6")
    moedas_b = [1, 3, 4]
    troco_b = 6
    qtd_g_b, esc_g_b, _ = troco_guloso(moedas_b, troco_b)
    qtd_pd_b, esc_pd_b, _ = troco_pd(moedas_b, troco_b)
    print(
        f"  > Guloso: {qtd_g_b} moedas {esc_g_b} (Ótimo? {'Sim' if qtd_g_b == qtd_pd_b else 'Não'})"
    )
    print(f"  > PD:     {qtd_pd_b} moedas {esc_pd_b} (Ótimo garantido)")

    # 5. ALGORITMO GULOSO: Seleção de Atividades
    print("\n--- 5. Algoritmo Guloso (Seleção de Atividades) ---")
    atividades = [
        (1, 4),
        (3, 5),
        (0, 6),
        (5, 7),
        (3, 9),
        (5, 9),
        (6, 10),
        (8, 11),
        (8, 12),
        (2, 14),
        (12, 16),
    ]
    selec, comps_ativ = selecao_atividades(atividades)
    print(f"Total de atividades propostas: {len(atividades)}")
    print(f"Atividades selecionadas (sem sobreposição): {len(selec)} -> {selec}")


if __name__ == "__main__":
    executar_experimento()
