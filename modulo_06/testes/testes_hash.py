import os
import sys
import time
import random


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from tabela_hash import TabelaHash


def gerar_chaves_unicas(quantidade, valor_max=1_000_000):
   
    return random.sample(range(valor_max), quantidade)


def executar_experimento():

    capacidade = 10000
    fatores_carga = [0.25, 0.50, 0.75, 0.90]
    num_repeticoes = 5

    
    print(f"Capacidade fixa da tabela (M): {capacidade}")
    print(f"Fatores de carga avaliados: 25%, 50%, 75% e 90%")
    print(f"Repetições por cenário: {num_repeticoes}")
    

    print(
        f"{'Carga':<8} | {'N':<6} | {'Tempo Ins. (ms)':<15} | {'Tempo Busca (ms)':<16} | {'Colisões':<10} | {'Comp/Busca':<10}"
    )
    print("-" * 80)

    resultados = []

    for fator in fatores_carga:
        n = int(capacidade * fator)

        tempos_ins = []
        tempos_busca = []
        colisoes = []
        comp_por_busca = []

        for _ in range(num_repeticoes):
            chaves = gerar_chaves_unicas(n)
            tabela = TabelaHash(capacidade=capacidade)

            # Inserção
            inicio_ins = time.perf_counter()
            for c in chaves:
                tabela.inserir(c, f"val_{c}")
            fim_ins = time.perf_counter()

            #  Busca
            tabela.comparacoes = 0
            inicio_busca = time.perf_counter()
            for c in chaves:
                tabela.buscar(c)
            fim_busca = time.perf_counter()

            tempos_ins.append((fim_ins - inicio_ins) * 1000.0)
            tempos_busca.append((fim_busca - inicio_busca) * 1000.0)
            colisoes.append(tabela.colisoes)
            comp_por_busca.append(tabela.comparacoes / n if n > 0 else 0)

        media_t_ins = sum(tempos_ins) / len(tempos_ins)
        media_t_busca = sum(tempos_busca) / len(tempos_busca)
        media_colisoes = sum(colisoes) / len(colisoes)
        media_comp = sum(comp_por_busca) / len(comp_por_busca)

        resultados.append(
            (
                f"{int(fator*100)}%",
                n,
                media_t_ins,
                media_t_busca,
                media_colisoes,
                media_comp,
            )
        )

        print(
            f"{int(fator*100):<2}%      | {n:<6} | {media_t_ins:>12.2f} ms | {media_t_busca:>13.2f} ms | {media_colisoes:>10.0f} | {media_comp:>10.2f}"
        )



if __name__ == "__main__":
    executar_experimento()
