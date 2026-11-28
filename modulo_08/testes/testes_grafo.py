import os
import random
import sys
import time
from grafo import GrafoLista, GrafoMatriz, resolver_labirinto

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


def gerar_grafo(num_vertices, densidade=0.1):
    g_mat = GrafoMatriz(num_vertices)
    g_lis = GrafoLista(num_vertices)

    arestas_possiveis = []
    for u in range(num_vertices):
        for v in range(u + 1, num_vertices):
            arestas_possiveis.append((u, v))

    total = int(len(arestas_possiveis) * densidade)
    selecionadas = random.sample(arestas_possiveis, total)

    for u, v in selecionadas:
        peso = random.randint(1, 20)
        g_mat.adicionar_aresta(u, v, peso)
        g_lis.adicionar_aresta(u, v, peso)

    return g_mat, g_lis, len(selecionadas)


def executar_experimento():
    print("=" * 95)
    print("PROJETO A3 - EDAA | EXPERIMENTO CONTROLADO: MÓDULO 08 (GRAFOS)")
    print("Comparação: Matriz de Adjacência vs. Lista de Adjacência (Memória e Tempo)")
    print("=" * 95)

    cenarios = [
        (100, 0.05, "Esparso"),
        (100, 0.60, "Denso"),
        (300, 0.05, "Esparso"),
        (300, 0.60, "Denso"),
    ]

    cabecalho = (
        f"{'Vértices':<8} | {'Tipo':<8} | {'Arestas':<8} | "
        f"{'Mem. Matriz(KB)':<16} | {'Mem. Lista(KB)':<15} | "
        f"{'BFS Mat(ms)':<12} | {'BFS Lis(ms)':<12}"
    )
    print(cabecalho)
    print("-" * 95)

    for v, dens, tipo in cenarios:
        g_mat, g_lis, total_arestas = gerar_grafo(v, dens)

        mem_mat = g_mat.consumo_memoria_bytes() / 1024
        mem_lis = g_lis.consumo_memoria_bytes() / 1024

        # BFS na Matriz
        ini = time.perf_counter()
        _ = g_mat.obter_vizinhos(0)
        fim = time.perf_counter()
        tempo_mat = (fim - ini) * 1000

        # BFS na Lista
        ini = time.perf_counter()
        _ = g_lis.bfs(0)
        fim = time.perf_counter()
        tempo_lis = (fim - ini) * 1000

        print(
            f"{v:<8} | {tipo:<8} | {total_arestas:<8} | "
            f"{mem_mat:<16.2f} | {mem_lis:<15.2f} | "
            f"{tempo_mat:<12.4f} | {tempo_lis:<12.4f}"
        )

    print("\n" + "=" * 95)
    print("VALIDAÇÃO DOS CASOS DE USO (DIJKSTRA, PRIM E LABIRINTO)")
    print("=" * 95)

    # Teste Labirinto
    labirinto = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 0, 0, 0],
        [0, 0, 0, 1, 0],
    ]
    caminho = resolver_labirinto(labirinto, (0, 0), (4, 4))
    print(
        f"1. Labirinto 5x5: Caminho encontrado com {len(caminho)} passos -> {caminho}"
    )

    # Teste Dijkstra e Prim
    _, g_teste, _ = gerar_grafo(6, 0.5)
    dist, _ = g_teste.dijkstra(0)
    custo, arestas_mst = g_teste.prim()
    print(f"2. Dijkstra a partir do vértice 0: Distâncias calculadas: {dist}")
    print(
        f"3. Prim (MST): Custo total = {custo}, total de arestas = {len(arestas_mst)}"
    )


if __name__ == "__main__":
    executar_experimento()
