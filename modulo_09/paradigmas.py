import time


# ==========================================
# 1. DIVISÃO E CONQUISTA (MERGE SORT)
# ==========================================
def merge_sort(vetor):
    comparacoes = [0]

    def _sort(arr):
        if len(arr) <= 1:
            return arr

        meio = len(arr) // 2
        esq = _sort(arr[:meio])
        dir_ = _sort(arr[meio:])

        return _merge(esq, dir_)

    def _merge(esq, dir_):
        res = []
        i = j = 0
        while i < len(esq) and j < len(dir_):
            comparacoes[0] += 1
            if esq[i] <= dir_[j]:
                res.append(esq[i])
                i += 1
            else:
                res.append(dir_[j])
                j += 1
        res.extend(esq[i:])
        res.extend(dir_[j:])
        return res

    inicio = time.perf_counter()
    ordenado = _sort(vetor)
    fim = time.perf_counter()
    return ordenado, comparacoes[0], (fim - inicio) * 1000


# ==========================================
# 2. PROGRAMAÇÃO DINÂMICA
# ==========================================
def mochila_pd(capacidade, pesos, valores):
    n = len(pesos)
    tabela = [[0] * (capacidade + 1) for _ in range(n + 1)]
    operacoes = 0

    for i in range(1, n + 1):
        for w in range(capacidade + 1):
            operacoes += 1
            if pesos[i - 1] <= w:
                tabela[i][w] = max(
                    valores[i - 1] + tabela[i - 1][w - pesos[i - 1]], tabela[i - 1][w]
                )
            else:
                tabela[i][w] = tabela[i - 1][w]

    # Recuperação dos itens escolhidos
    w = capacidade
    itens_escolhidos = []
    for i in range(n, 0, -1):
        if tabela[i][w] != tabela[i - 1][w]:
            itens_escolhidos.append(i - 1)
            w -= pesos[i - 1]

    return tabela[n][capacidade], itens_escolhidos, operacoes


def lcs_pd(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    comparacoes = 0

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            comparacoes += 1
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # Reconstrução da subsequência
    i, j = m, n
    lcs = []
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    return "".join(reversed(lcs)), dp[m][n], comparacoes


# ==========================================
# 3. ALGORITMOS GULOSOS E COMPARAÇÃO
# ==========================================
def troco_guloso(moedas, valor):
    # Moedas devem estar ordenadas de forma decrescente
    moedas_ord = sorted(moedas, reverse=True)
    qtd_moedas = 0
    escolhidas = []
    operacoes = 0

    for m in moedas_ord:
        while valor >= m:
            operacoes += 1
            valor -= m
            qtd_moedas += 1
            escolhidas.append(m)

    if valor == 0:
        return qtd_moedas, escolhidas, operacoes
    return None, [], operacoes


def troco_pd(moedas, valor):
    # Solução ótima sempre garantida via Programação Dinâmica
    dp = [float("inf")] * (valor + 1)
    dp[0] = 0
    origem = [-1] * (valor + 1)
    operacoes = 0

    for i in range(1, valor + 1):
        for m in moedas:
            operacoes += 1
            if i - m >= 0 and dp[i - m] + 1 < dp[i]:
                dp[i] = dp[i - m] + 1
                origem[i] = m

    if dp[valor] == float("inf"):
        return None, [], operacoes

    escolhidas = []
    curr = valor
    while curr > 0:
        escolhidas.append(origem[curr])
        curr -= origem[curr]

    return dp[valor], escolhidas, operacoes


def selecao_atividades(atividades):
    # atividades: lista de tuplas (inicio, fim)
    # Ordena pelo horário de término (estratégia gulosa)
    atividades_ord = sorted(atividades, key=lambda x: x[1])
    selecionadas = []
    fim_anterior = -1
    comparacoes = 0

    for ini, fim in atividades_ord:
        comparacoes += 1
        if ini >= fim_anterior:
            selecionadas.append((ini, fim))
            fim_anterior = fim

    return selecionadas, comparacoes
