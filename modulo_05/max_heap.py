# ---- Max heap ----
class Heap:
    def __init__(self):
        self.dados = []
        self.comparacoes = 0
        self.trocas = 0

    def inserir(self, valor):
        self.dados.append(valor)
        self.heapify_up(len(self.dados) - 1)

    def remover(self):
        if len(self.dados) == 0:
            return None
        elif len(self.dados) == 1:
            return self.dados.pop()
        else:
            raiz = self.dados[0]
            self.dados[0] = self.dados.pop()
            self.heapify_down(0)
            return raiz

    def heapify_up(self, i):
        pai = (i - 1) // 2

        while i > 0 and self.dados[i] > self.dados[pai]:
            self.comparacoes += 1
            self.dados[i], self.dados[pai] = self.dados[pai], self.dados[i]
            self.trocas += 1

            i = pai
            pai = (i - 1) // 2

        return i, self.comparacoes, self.trocas

    def heapify_down(self, i):
        while True:
            filho_dir = 2 * i + 2
            filho_esq = 2 * i + 1
            maior = i

            if filho_dir < len(self.dados):
                self.comparacoes += 1
                if self.dados[filho_dir] > self.dados[maior]:
                    maior = filho_dir
            if filho_esq < len(self.dados):
                self.comparacoes += 1
                if self.dados[filho_esq] > self.dados[maior]:
                    maior = filho_esq
            if maior != i:
                self.dados[i], self.dados[maior] = self.dados[maior], self.dados[i]
                self.trocas += 1
                i = maior
            else:
                break
        return self.comparacoes, self.trocas
