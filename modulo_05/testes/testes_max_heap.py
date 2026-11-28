import os
import random
import sys
import time

# Garante que o Python encontre o módulo max_heap.py mesmo se executado dentro da pasta 'testes'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from max_heap import Heap


def entrada_de_dados(tamanho, valor_min=0, valor_max=1_000_000):
    return [random.randint(valor_min, valor_max) for _ in range(tamanho)]


def executar_experimento():
    tamanhos = [1000, 5000, 10000, 50000, 100000]
    num_repeticoes = 5

    print("=" * 80)
    print("PROJETO A3 - EDAA | EXPERIMENTO CONTROLADO: MÓDULO 05 (MAX-HEAP)")
    print(f"Cenários de teste (N): {tamanhos}")
    print(f"Repetições por cenário: {num_repeticoes}")
    print("=" * 80)

    # ---- INSERIR ----
    print("\n>>> 1. EXPERIMENTO DE INSERÇÃO (Construção do Heap)")
    print(
        f"{'N':<8} | {'Tempo Médio':<13} | {'Tempo Mín':<11} | {'Tempo Máx':<11} | {'Comparações':<13} | {'Trocas':<10}"
    )
    print("-" * 80)

    resultados_insercao = []

    for n in tamanhos:
        tempos = []
        comparacoes = []
        trocas = []

        for _ in range(num_repeticoes):
            dados = entrada_de_dados(n)
            heap = Heap()

            inicio = time.perf_counter()
            for valor in dados:
                heap.inserir(valor)
            fim = time.perf_counter()

            tempo_ms = (fim - inicio) * 1000.0
            tempos.append(tempo_ms)
            comparacoes.append(heap.comparacoes)
            trocas.append(heap.trocas)

        tempo_medio = sum(tempos) / len(tempos)
        tempo_min = min(tempos)
        tempo_max = max(tempos)
        comp_media = sum(comparacoes) / len(comparacoes)
        troca_media = sum(trocas) / len(trocas)

        resultados_insercao.append(
            (n, tempo_medio, tempo_min, tempo_max, comp_media, troca_media)
        )

        print(
            f"{n:<8} | {tempo_medio:>9.2f} ms | {tempo_min:>7.2f} ms | {tempo_max:>7.2f} ms | {comp_media:>13.0f} | {troca_media:>10.0f}"
        )

    # 2. ---- REMOVER ----
    print("\n>>> 2. EXPERIMENTO DE REMOÇÃO (Extração do Máximo até esvaziar)")
    print(
        f"{'N':<8} | {'Tempo Médio':<13} | {'Tempo Mín':<11} | {'Tempo Máx':<11} | {'Comparações':<13} | {'Trocas':<10}"
    )
    print("-" * 80)

    resultados_remocao = []

    for n in tamanhos:
        tempos = []
        comparacoes = []
        trocas = []

        for _ in range(num_repeticoes):
            dados = entrada_de_dados(n)
            heap = Heap()
            for valor in dados:
                heap.inserir(valor)

            heap.comparacoes = 0
            heap.trocas = 0

            inicio = time.perf_counter()
            while len(heap.dados) > 0:
                heap.remover()
            fim = time.perf_counter()

            tempo_ms = (fim - inicio) * 1000.0
            tempos.append(tempo_ms)
            comparacoes.append(heap.comparacoes)
            trocas.append(heap.trocas)

        tempo_medio = sum(tempos) / len(tempos)
        tempo_min = min(tempos)
        tempo_max = max(tempos)
        comp_media = sum(comparacoes) / len(comparacoes)
        troca_media = sum(trocas) / len(trocas)

        resultados_remocao.append(
            (n, tempo_medio, tempo_min, tempo_max, comp_media, troca_media)
        )

        print(
            f"{n:<8} | {tempo_medio:>9.2f} ms | {tempo_min:>7.2f} ms | {tempo_max:>7.2f} ms | {comp_media:>13.0f} | {troca_media:>10.0f}"
        )

    # 3. EXPORTAÇÃO OPCIONAL PARA CSV (Para facilitar gráficos/relatório)
    caminho_csv = os.path.join(os.path.dirname(__file__), "resultados_modulo_05.csv")
    try:
        with open(caminho_csv, "w", encoding="utf-8") as f:
            f.write(
                "Operacao;N;Tempo_Medio_ms;Tempo_Min_ms;Tempo_Max_ms;Comparacoes_Medias;Trocas_Medias\n"
            )
            for r in resultados_insercao:
                f.write(
                    f"Insercao;{r[0]};{r[1]:.4f};{r[2]:.4f};{r[3]:.4f};{r[4]:.0f};{r[5]:.0f}\n"
                )
            for r in resultados_remocao:
                f.write(
                    f"Remocao;{r[0]};{r[1]:.4f};{r[2]:.4f};{r[3]:.4f};{r[4]:.0f};{r[5]:.0f}\n"
                )
        print(f"\n[SUCESSO] Planilha de métricas salva em: {caminho_csv}")
    except Exception as e:
        print(f"\nAviso: não foi possível salvar o CSV: {e}")

    print("\n" + "=" * 80)
    print("Experimento concluído com sucesso!")
    print("=" * 80)


if __name__ == "__main__":
    executar_experimento()
