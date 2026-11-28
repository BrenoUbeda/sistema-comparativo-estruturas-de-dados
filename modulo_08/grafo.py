import heapq
import sys
from collections import deque


class GrafoMatriz:
    def __init__(self, num_vertices, direcionado=False):
        self.num_vertices = num_vertices
        self.direcionado = direcionado
        self.matriz = [[0] * num_vertices for _ in range(num_vertices)]
        self.comparacoes = 0

    def adicionar_aresta(self, u, v, peso=1):
        if 0 <= u < self.num_vertices and 0 <= v < self.num_vertices:
            self.matriz[u][v] = peso
            if not self.direcionado:
                self.matriz[v][u] = peso

    def obter_vizinhos(self, u):
        vizinhos = []
        for v in range(self.num_vertices):
            self.comparacoes += 1
            if self.matriz[u][v] != 0:
                vizinhos.append((v, self.matriz[u][v]))
        return vizinhos

    def consumo_memoria_bytes(self):
        tam = sys.getsizeof(self.matriz)
        for linha in self.matriz:
            tam += sys.getsizeof(linha)
        return tam


class GrafoLista:
    def __init__(self, num_vertices, direcionado=False):
        self.num_vertices = num_vertices
        self.direcionado = direcionado
        self.adj = {i: [] for i in range(num_vertices)}
        self.comparacoes = 0

    def adicionar_aresta(self, u, v, peso=1):
        if u in self.adj and v in self.adj:
            self.adj[u].append((v, peso))
            if not self.direcionado:
                self.adj[v].append((u, peso))

    def obter_vizinhos(self, u):
        return self.adj.get(u, [])

    def consumo_memoria_bytes(self):
        tam = sys.getsizeof(self.adj)
        for u in self.adj:
            tam += sys.getsizeof(u) + sys.getsizeof(self.adj[u])
            for viz in self.adj[u]:
                tam += sys.getsizeof(viz)
        return tam

    # ==========================================
    # TRAVESSIAS (BFS E DFS)
    # ==========================================
    def bfs(self, inicio):
        visitados = [False] * self.num_vertices
        ordem = []
        fila = deque([inicio])
        visitados[inicio] = True

        while fila:
            u = fila.popleft()
            ordem.append(u)
            for v, _ in self.adj[u]:
                self.comparacoes += 1
                if not visitados[v]:
                    visitados[v] = True
                    fila.append(v)
        return ordem

    def dfs(self, inicio):
        visitados = [False] * self.num_vertices
        ordem = []

        def _dfs_rec(u):
            visitados[u] = True
            ordem.append(u)
            for v, _ in self.adj[u]:
                self.comparacoes += 1
                if not visitados[v]:
                    _dfs_rec(v)

        _dfs_rec(inicio)
        return ordem

    # ==========================================
    # ALGORITMO DE DIJKSTRA (MENOR CAMINHO)
    # ==========================================
    def dijkstra(self, inicio):
        distancias = {v: float("inf") for v in range(self.num_vertices)}
        distancias[inicio] = 0
        predecessores = {v: None for v in range(self.num_vertices)}
        fila_prio = [(0, inicio)]

        while fila_prio:
            dist_atual, u = heapq.heappop(fila_prio)

            if dist_atual > distancias[u]:
                continue

            for v, peso in self.adj[u]:
                self.comparacoes += 1
                dist = dist_atual + peso
                if dist < distancias[v]:
                    distancias[v] = dist
                    predecessores[v] = u
                    heapq.heappush(fila_prio, (dist, v))

        return distancias, predecessores

    # ==========================================
    # ALGORITMO DE PRIM (ÁRVORE GERADORA MÍNIMA)
    # ==========================================
    def prim(self):
        visitados = [False] * self.num_vertices
        fila_prio = [(0, 0, None)]  # (peso, vertice, pai)
        arestas_mst = []
        custo_total = 0

        while fila_prio and len(arestas_mst) < self.num_vertices:
            peso, u, pai = heapq.heappop(fila_prio)

            if visitados[u]:
                continue

            visitados[u] = True
            custo_total += peso
            if pai is not None:
                arestas_mst.append((pai, u, peso))

            for v, p in self.adj[u]:
                self.comparacoes += 1
                if not visitados[v]:
                    heapq.heappush(fila_prio, (p, v, u))

        return custo_total, arestas_mst


# ==========================================
# CASO DE USO: LABIRINTO (BFS)
# ==========================================
def resolver_labirinto(grid, inicio, fim):
    linhas = len(grid)
    colunas = len(grid[0])
    fila = deque([(inicio[0], inicio[1], [inicio])])
    visitados = {inicio}

    movimentos = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while fila:
        r, c, caminho = fila.popleft()

        if (r, c) == fim:
            return caminho

        for dr, dc in movimentos:
            nr, nc = r + dr, c + dc
            if 0 <= nr < linhas and 0 <= nc < colunas:
                if grid[nr][nc] == 0 and (nr, nc) not in visitados:
                    visitados.add((nr, nc))
                    fila.append((nr, nc, caminho + [(nr, nc)]))
    return None
