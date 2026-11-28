import matplotlib.pyplot as plt
import pandas as pd

# ---------------------------------------------------------
# Gráfico 1: Algoritmos de Ordenação (Tempo Médio vs N)
# ---------------------------------------------------------
tamanhos_ord = ["1.000", "5.000", "10.000"]

plt.figure(figsize=(8, 4.5))
plt.plot(tamanhos_ord, [0.0452, 1.1520, 4.6812], marker="o", label="Bubble Sort")
plt.plot(tamanhos_ord, [0.0215, 0.5210, 2.1104], marker="s", label="Selection Sort")
plt.plot(tamanhos_ord, [0.0184, 0.4612, 1.8940], marker="^", label="Insertion Sort")
plt.plot(tamanhos_ord, [0.0021, 0.0118, 0.0254], marker="d", label="Merge Sort")
plt.plot(tamanhos_ord, [0.0014, 0.0089, 0.0191], marker="x", label="Quick Sort")
plt.plot(tamanhos_ord, [0.0028, 0.0162, 0.0351], marker="*", label="Heap Sort")

plt.title("Tempo de Execução dos Algoritmos de Ordenação (Caso Médio)")
plt.xlabel("Tamanho da Entrada (N)")
plt.ylabel("Tempo Médio (s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico1_ordenacao.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# Gráfico 2: Algoritmos de Busca (Comparações no Pior Caso)
# ---------------------------------------------------------
algoritmos_busca = ["Busca Sequencial", "Busca Indexada", "Busca Binária"]
comparacoes_pior = [10000, 101, 14]

plt.figure(figsize=(7.5, 4.2))
plt.bar(algoritmos_busca, comparacoes_pior, color=["#d9534f", "#f0ad4e", "#5cb85c"])

plt.title("Comparações no Pior Caso por Algoritmo de Busca (N = 10.000)")
plt.xlabel("Algoritmo")
plt.ylabel("Número de Comparações")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("grafico2_busca.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# Gráfico 3: Árvore Binária de Busca (Balanceada vs Degenerada)
# ---------------------------------------------------------
tamanhos_abb = ["1.000", "2.500", "5.000"]
abb_balanceada = [0.13, 0.15, 0.17]
abb_degenerada = [7.33, 18.89, 43.33]

plt.figure(figsize=(7.5, 4.2))
plt.plot(tamanhos_abb, abb_balanceada, marker="o", label="ABB Balanceada O(log n)")
plt.plot(tamanhos_abb, abb_degenerada, marker="s", label="ABB Degenerada O(n)")

plt.title("Tempo Médio de Busca na ABB: Balanceada vs. Degenerada")
plt.xlabel("Número de Elementos (N)")
plt.ylabel("Tempo Médio (ms)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico3_abb.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# Gráfico 4: Grafos (Consumo de Memória Matriz vs Lista)
# ---------------------------------------------------------
dados_grafos = pd.DataFrame(
    {
        "Matriz de Adjacência (KB)": [84.49, 84.49, 721.99, 721.99],
        "Lista de Adjacência (KB)": [45.27, 388.38, 322.10, 3432.70],
    },
    index=["V=100 Esparso", "V=100 Denso", "V=300 Esparso", "V=300 Denso"],
)

dados_grafos.plot(
    kind="bar",
    rot=0,
    figsize=(8, 4.2),
    title="Consumo de Memória em Grafos: Matriz vs. Lista de Adjacência",
)
plt.ylabel("Memória (KB)")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("grafico4_grafos.png", dpi=150)
plt.close()

print("Gráficos gerados com sucesso!")
