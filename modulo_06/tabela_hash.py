class Elemento:
    def __init__(self, chave, valor):
        self.chave = chave
        self.valor = valor


class TabelaHash:
    def __init__(self, capacidade=1000):
        self.capacidade = capacidade
        self.tabela = [[] for _ in range(self.capacidade)]
        self.tamanho = 0
        self.colisoes = 0
        self.comparacoes = 0

    def hash(self, chave):
        return chave % self.capacidade

    def inserir(self, chave, valor):
        idx = self.hash(chave)
        encadeamento = self.tabela[idx]

        for item in encadeamento:
            if item.chave == chave:
                item.valor = valor
                return
        if len(encadeamento) > 0:
            self.colisoes += 1

        encadeamento.append(Elemento(chave, valor))
        self.tamanho += 1

    def buscar(self, chave):
        idx = self.hash(chave)
        encadeamento = self.tabela[idx]

        for item in encadeamento:
            self.comparacoes += 1
            if item.chave == chave:
                return item.valor
        return None

    def remover(self, chave):
        idx = self.hash(chave)
        encadeamento = self.tabela[idx]

        for item in encadeamento:
            if item.chave == chave:
                encadeamento.remove(item)
                self.tamanho -= 1
                return True
        return False
