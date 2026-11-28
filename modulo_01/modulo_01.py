# --- 1. LISTA SEQUENCIAL ---
class ListaSequencial:
    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.posicoes = [None] * capacidade
        self.tamanho = 0

    def inserir(self, i, v):
        if self.tamanho < self.capacidade and 0 <= i <= self.tamanho:
            for p in range(self.tamanho - 1, i - 1, -1):
                self.posicoes[p + 1] = self.posicoes[p]
            self.posicoes[i] = v
            self.tamanho += 1
            return True
        return False

    def remover(self, i):
        if 0 <= i < self.tamanho:
            valor_removido = self.posicoes[i]
            for p in range(i, self.tamanho - 1):
                self.posicoes[p] = self.posicoes[p + 1]
            self.posicoes[self.tamanho - 1] = None
            self.tamanho -= 1
            return valor_removido
        return None

    def buscar(self, v):
        for p in range(0, self.tamanho):
            if self.posicoes[p] == v:
                return p
        return -1

    def atualizar(self, i, v):
        if 0 <= i < self.tamanho:
            self.posicoes[i] = v
            return True
        return False

    def percorrer(self):
        return [self.posicoes[i] for i in range(self.tamanho)]


# --- 2. LISTA ENCADEADA SIMPLES ---
class No:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None


class ListaEncadeada:
    def __init__(self):
        self.head = None
        self.tail = None
        self.tamanho = 0

    def inserir_inicio(self, v):
        novo = No(v)
        if self.head is None:
            self.head = novo
            self.tail = novo
        else:
            novo.proximo = self.head
            self.head = novo
        self.tamanho += 1

    def inserir_fim(self, v):
        novo = No(v)
        if self.head is None:
            self.head = novo
            self.tail = novo
        else:
            self.tail.proximo = novo
            self.tail = novo
        self.tamanho += 1

    def remover_inicio(self):
        if self.head is None:
            return None
        removido = self.head.dado
        self.head = self.head.proximo
        if self.head is None:
            self.tail = None
        self.tamanho -= 1
        return removido

    def buscar(self, v):
        atual = self.head
        idx = 0
        while atual:
            if atual.dado == v:
                return idx
            atual = atual.proximo
            idx += 1
        return -1

    def percorrer(self):
        elementos = []
        atual = self.head
        while atual:
            elementos.append(atual.dado)
            atual = atual.proximo
        return elementos


# --- 3. PILHA ---
class Pilha:
    def __init__(self):
        self.topo = None
        self.tamanho = 0

    def push(self, v):
        novo = No(v)
        novo.proximo = self.topo
        self.topo = novo
        self.tamanho += 1

    def pop(self):
        if self.topo is None:
            return None
        removido = self.topo.dado
        self.topo = self.topo.proximo
        self.tamanho -= 1
        return removido

    def peek(self):
        return self.topo.dado if self.topo else None


# --- 4. FILA ---
class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0

    def enqueue(self, v):
        novo = No(v)
        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo
        self.tamanho += 1

    def dequeue(self):
        if self.inicio is None:
            return None
        removido = self.inicio.dado
        self.inicio = self.inicio.proximo
        if self.inicio is None:
            self.fim = None
        self.tamanho -= 1
        return removido

    def front(self):
        return self.inicio.dado if self.inicio else None
