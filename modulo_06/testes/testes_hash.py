import os
import sys
import time
import random

# Ajuste do caminho para importar tabela_hash.py da pasta pai
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from tabela_hash import TabelaHash


def gerar_chaves_unicas(quantidade, valor_max=1_000_000):
    # Gera chaves aleatórias sem repetição no intervalo especificado
    return random.sample(range(valor_max), quantidade)


def executar_experimento():
    # Parâmetros do experimento (PDF A3: 25%, 50%, 75% e 90%)
    capacidade = 10000
    fatores_carga = [0.25, 0.50, 0.75, 0.90]
    num_repeticoes = 5

    print("=" * 80)
    print("PROJETO A3 - EDAA | EXPERIMENTO CONTROLADO: MÓDULO 06 (TABELA HASH)")
    print(f"Capacidade fixa da tabela (M): {capacidade}")
    print(f"Fatores de carga avaliados: 25%, 50%, 75% e 90%")
    print(f"Repetições por cenário: {num_repeticoes}")
    print("=" * 80)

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

            # 1. Medição da Inserção
            inicio_ins = time.perf_counter()
            for c in chaves:
                tabela.inserir(c, f"val_{c}")
            fim_ins = time.perf_counter()

            # 2. Medição da Busca
            tabela.comparacoes = 0
            inicio_busca = time.perf_counter()
            for c in chaves:
                tabela.buscar(c)
            fim_busca = time.perf_counter()

            # Coleta de métricas da repetição
            tempos_ins.append((fim_ins - inicio_ins) * 1000.0)
            tempos_busca.append((fim_busca - inicio_busca) * 1000.0)
            colisoes.append(tabela.colisoes)
            comp_por_busca.append(tabela.comparacoes / n if n > 0 else 0)

        # Médias das repetições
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

    # Exportação para CSV para os gráficos do relatório
    caminho_csv = os.path.join(os.path.dirname(__file__), "resultados_modulo_06.csv")
    try:
        with open(caminho_csv, "w", encoding="utf-8") as f:
            f.write(
                "Fator_Carga;N;Tempo_Ins_ms;Tempo_Busca_ms;Colisoes;Comp_Medias_Por_Busca\n"
            )
            for r in resultados:
                f.write(f"{r[0]};{r[1]};{r[2]:.4f};{r[3]:.4f};{r[4]:.0f};{r[5]:.2f}\n")
        print(f"\n[SUCESSO] Planilha salva em: {caminho_csv}")
    except Exception as e:
        print(f"\nAviso: não foi possível salvar o CSV: {e}")

    print("=" * 80)
    print("Experimento do Módulo 06 concluído com sucesso!")
    print("=" * 80)


if __name__ == "__main__":
    executar_experimento()
