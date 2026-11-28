import os
import sys
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from modulo_01 import Fila, ListaEncadeada, ListaSequencial, Pilha


def executar_experimento():
    tamanhos = [1000, 5000, 10000]
    print("\n=== EXPERIMENTO MÓDULO 1: DESEMPENHO DE OPERAÇÕES ===")
    print(
        f"{'Estrutura':<20} | {'Operação':<10} | {'N=1.000 (s)':<12} | {'N=5.000 (s)':<12} | {'N=10.000 (s)':<12}"
    )
    print("-" * 75)

    tempos_seq_ins, tempos_enc_ins = [], []
    tempos_seq_rem, tempos_enc_rem = [], []

    for n in tamanhos:
        # Lista Sequencial (Inserção no início - pior caso O(N))
        l_seq = ListaSequencial(n)
        t0 = time.perf_counter()
        for i in range(n):
            l_seq.inserir(0, i)
        tempos_seq_ins.append(time.perf_counter() - t0)

        # Lista Encadeada (Inserção no início - O(1))
        l_enc = ListaEncadeada()
        t0 = time.perf_counter()
        for i in range(n):
            l_enc.inserir_inicio(i)
        tempos_enc_ins.append(time.perf_counter() - t0)

        # Lista Sequencial (Remoção no início - pior caso O(N))
        t0 = time.perf_counter()
        for _ in range(n):
            l_seq.remover(0)
        tempos_seq_rem.append(time.perf_counter() - t0)

        # Lista Encadeada (Remoção no início - O(1))
        t0 = time.perf_counter()
        for _ in range(n):
            l_enc.remover_inicio()
        tempos_enc_rem.append(time.perf_counter() - t0)

    print(
        f"{'Lista Sequencial':<20} | {'Inserção':<10} | {tempos_seq_ins[0]:<12.6f} | {tempos_seq_ins[1]:<12.6f} | {tempos_seq_ins[2]:<12.6f}"
    )
    print(
        f"{'Lista Encadeada':<20} | {'Inserção':<10} | {tempos_enc_ins[0]:<12.6f} | {tempos_enc_ins[1]:<12.6f} | {tempos_enc_ins[2]:<12.6f}"
    )
    print(
        f"{'Lista Sequencial':<20} | {'Remoção':<10} | {tempos_seq_rem[0]:<12.6f} | {tempos_seq_rem[1]:<12.6f} | {tempos_seq_rem[2]:<12.6f}"
    )
    print(
        f"{'Lista Encadeada':<20} | {'Remoção':<10} | {tempos_enc_rem[0]:<12.6f} | {tempos_enc_rem[1]:<12.6f} | {tempos_enc_rem[2]:<12.6f}"
    )


if __name__ == "__main__":
    executar_experimento()
