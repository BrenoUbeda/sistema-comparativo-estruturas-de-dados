class No:
    def __init__(self, val):
        self.val = val
        self.esquerda = None
        self.direita = None


class ArvoreBinaria:
    def __init__(self):
        self.raiz = None
        self.comparacoes = 0
        self.tamanho = 0

    def inserir(self, val):
        self.raiz = self.inserir_rec(self.raiz, val)
        self.tamanho += 1

    def inserir_rec(self, no_atual, val):
        if no_atual is None:
            return No(val)

        self.comparacoes += 1

        if val < no_atual.val:
            no_atual.esquerda = self.inserir_rec(no_atual.esquerda, val)
        elif val > no_atual.val:
            no_atual.direita = self.inserir_rec(no_atual.direita, val)

        return no_atual

    def buscar(self, val):
        return self.buscar_rec(self.raiz, val)

    def buscar_rec(self, no_atual, val):
        if no_atual is None:
            return False

        self.comparacoes += 1

        if val == no_atual.val:
            return True

        if val < no_atual.val:
            return self.buscar_rec(no_atual.esquerda, val)
        else:
            return self.buscar_rec(no_atual.direita, val)

    def remover(self, val):
        if self.buscar(val):
            self.raiz = self.remover_rec(self.raiz, val)
            self.tamanho -= 1
            return True
        return False

    def remover_rec(self, no_atual, val):
        if no_atual is None:
            return None

        self.comparacoes += 1

        if val < no_atual.val:
            no_atual.esquerda = self.remover_rec(no_atual.esquerda, val)
        elif val > no_atual.val:
            no_atual.direita = self.remover_rec(no_atual.direita, val)
        else:

            if no_atual.esquerda is None:
                return no_atual.direita
            elif no_atual.direita is None:
                return no_atual.esquerda

            sucessor = self._minimo(no_atual.direita)
            no_atual.val = sucessor.val
            no_atual.direita = self.remover_rec(no_atual.direita, sucessor.val)

        return no_atual

    def _minimo(self, no):
        atual = no
        while atual.esquerda is not None:
            atual = atual.esquerda
        return atual

    def em_ordem(self):
        resultado = []
        self._em_ordem_rec(self.raiz, resultado)
        return resultado

    def _em_ordem_rec(self, no_atual, resultado):
        if no_atual is not None:
            self._em_ordem_rec(no_atual.esquerda, resultado)
            resultado.append(no_atual.val)
            self._em_ordem_rec(no_atual.direita, resultado)

    def pre_ordem(self):
        resultado = []
        self._pre_ordem_rec(self.raiz, resultado)
        return resultado

    def _pre_ordem_rec(self, no_atual, resultado):
        if no_atual is not None:
            resultado.append(no_atual.val)
            self._pre_ordem_rec(no_atual.esquerda, resultado)
            self._pre_ordem_rec(no_atual.direita, resultado)

    def pos_ordem(self):
        resultado = []
        self._pos_ordem_rec(self.raiz, resultado)
        return resultado

    def _pos_ordem_rec(self, no_atual, resultado):
        if no_atual is not None:
            self._pos_ordem_rec(no_atual.esquerda, resultado)
            self._pos_ordem_rec(no_atual.direita, resultado)
            resultado.append(no_atual.val)

    # CÁLCULO DA ALTURA

    def altura(self):
        return self._altura_rec(self.raiz)

    def _altura_rec(self, no_atual):
        if no_atual is None:
            return -1
        altura_esq = self._altura_rec(no_atual.esquerda)
        altura_dir = self._altura_rec(no_atual.direita)
        return 1 + max(altura_esq, altura_dir)
