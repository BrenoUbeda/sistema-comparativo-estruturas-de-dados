# Sistema para Comparação Experimental de Estruturas de Dados e Algoritmos

Projeto acadêmico desenvolvido na unidade curricular de **Estruturas de Dados e Análise de Algoritmos** (Ciência da Computação – Faculdade Una de Uberlândia). 

O sistema implementa e instrumenta estruturas de dados e algoritmos clássicos em **Python 3.11**, executando experimentos controlados para relacionar o desempenho empírico (tempo de execução, número de comparações, trocas e consumo de memória) com a análise assintótica teórica.

## Estrutura Modular do Projeto

* **Módulo 01 – Estruturas Lineares:** Lista Sequencial, Lista Encadeada, Pilha e Fila.
* **Módulo 02 – Algoritmos de Ordenação:** Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort e Heap Sort.
* **Módulo 03 – Algoritmos de Busca:** Busca Sequencial, Busca Binária e Busca Sequencial Indexada.
* **Módulo 04 – Recursão vs. Iteração:** Comparação de chamadas de pilha e tempo (Fibonacci e Busca Binária).
* **Módulo 05 – Heap e Fila de Prioridade:** Implementação de Max-Heap (inserção, extração e reorganização).
* **Módulo 06 – Tabelas Hash:** Dispersão com tratamento de colisões por encadeamento separado e análise de fator de carga.
* **Módulo 07 – Árvores de Busca:** Árvore Binária de Busca (ABB) em cenários balanceados e degenerados.
* **Módulo 08 – Grafos:** Matriz e Lista de Adjacência, BFS, DFS, Dijkstra, Prim e resolução de labirinto.
* **Módulo 09 – Paradigmas de Algoritmos:** Divisão e Conquista, Programação Dinâmica (Mochila 0/1, LCS) e Algoritmos Gulosos (Problema do Troco).
* **Experimentos:** Scripts de benchmark e geração de gráficos comparativos.

## Tecnologias Utilizadas

* **Linguagem:** Python 3.11
* **Bibliotecas:** `time`, `random`, `sys`, `matplotlib` e `pandas`

## Como Executar

```bash
# Clonar o repositório
git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
cd SEU-REPOSITORIO

# Instalar dependências para geração de gráficos
pip install matplotlib pandas

# Gerar os gráficos comparativos
python experimentos/gerar_graficos.py
