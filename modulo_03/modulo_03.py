def busca_sequencial(arr, chave):
    comparacoes = 0
    for i in range(len(arr)):
        comparacoes += 1
        if arr[i] == chave:
            return i, comparacoes
    return -1, comparacoes


def busca_binaria(arr, chave):
    comparacoes = 0
    inicio = 0
    fim = len(arr) - 1
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if arr[meio] == chave:
            return meio, comparacoes
        elif arr[meio] < chave:
            inicio = meio + 1
        else:
            fim = meio - 1
    return -1, comparacoes


def busca_sequencial_indexada(arr, tabela_indexada, tamanho_bloco, chave):
    comparacoes = 0
    bloco_target = -1
    for k, v in tabela_indexada:
        comparacoes += 1
        if chave <= k:
            bloco_target = v
            break
    if bloco_target == -1:
        bloco_target = tabela_indexada[-1][1]

    inicio = bloco_target
    fim = min(bloco_target + tamanho_bloco, len(arr))
    for i in range(inicio, fim):
        comparacoes += 1
        if arr[i] == chave:
            return i, comparacoes
    return -1, comparacoes
