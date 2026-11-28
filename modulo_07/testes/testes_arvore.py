import os
import random
import sys
import time
from arvore_binaria import ArvoreBinaria

sys.setrecursionlimit(50000)

# Ajuste de caminho para importar arvore_binaria.py da pasta pai
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


def executar_experimento():
    tamanhos = [1000, 2500, 5000]
    num_repeticoes = 5

    print("=" * 95)
    print(
        "PROJETO A3 - EDAA | EXPERIMENTO CONTROLADO: MÓDULO 07 (ÁRVORE BINÁRIA DE BUSCA)"
    )
    print("Comparação: Árvore Aproximadamente Balanceada vs. Árvore Degenerada")
    print(f"Repetições por cenário: {num_repeticoes}")
    print("=" * 95)

    cabecalho = (
        f"{'Tipo':<12} | {'N':<6} | {'Altura':<8} | {'Tempo Ins(ms)':<14} | "
        f"{'Tempo Busca(ms)':<16} | {'Comp/Busca':<12} | {'Tempo Rem(ms)':<14}"
    )
    print(cabecalho)
    print("-" * 95)

    for n in tamanhos:
        for tipo in ["Balanceada", "Degenerada"]:
            tempos_ins = []
            tempos_busca = []
            tempos_rem = []
            alturas = []
            comps_busca = []

            for _ in range(num_repeticoes):

                if tipo == "Balanceada":
                    dados = random.sample(range(n * 10), n)
                else:
                    dados = list(range(n))

                arv = ArvoreBinaria()

                ini_ins = time.perf_counter()
                for v in dados:
                    arv.inserir(v)
                fim_ins = time.perf_counter()
                tempos_ins.append((fim_ins - ini_ins) * 1000)
                alturas.append(arv.altura())

                amostra_busca = random.sample(dados, min(100, n))
                arv.comparacoes = 0
                ini_busca = time.perf_counter()
                for b in amostra_busca:
                    arv.buscar(b)
                fim_busca = time.perf_counter()
                tempos_busca.append((fim_busca - ini_busca) * 1000)
                comps_busca.append(arv.comparacoes / len(amostra_busca))

                amostra_rem = random.sample(dados, min(50, n))
                ini_rem = time.perf_counter()
                for r in amostra_rem:
                    arv.remover(r)
                fim_rem = time.perf_counter()
                tempos_rem.append((fim_rem - ini_rem) * 1000)

            med_ins = sum(tempos_ins) / num_repeticoes
            med_busca = sum(tempos_busca) / num_repeticoes
            med_rem = sum(tempos_rem) / num_repeticoes
            med_alt = sum(alturas) / num_repeticoes
            med_comp = sum(comps_busca) / num_repeticoes

            linha = (
                f"{tipo:<12} | {n:<6} | {med_alt:<8.0f} | {med_ins:<14.2f} | "
                f"{med_busca:<16.4f} | {med_comp:<12.1f} | {med_rem:<14.2f}"
            )
            print(linha)
        print("-" * 95)


if __name__ == "__main__":
    executar_experimento()
