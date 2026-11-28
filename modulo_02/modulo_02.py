import sys

sys.setrecursionlimit(200000)


class Metricas:
    def __init__(self):
        self.comparacoes = 0
        self.trocas = 0

    def reset(self):
        self.comparacoes = 0
        self.trocas = 0


def bubble_sort(arr, m):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            m.comparacoes += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                m.trocas += 1


def selection_sort(arr, m):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            m.comparacoes += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            m.trocas += 1


def insertion_sort(arr, m):
    for i in range(1, len(arr)):
        chave = arr[i]
        j = i - 1
        while j >= 0:
            m.comparacoes += 1
            if arr[j] > chave:
                arr[j + 1] = arr[j]
                m.trocas += 1
                j -= 1
            else:
                break
        arr[j + 1] = chave


def merge_sort(arr, m):
    if len(arr) > 1:
        meio = len(arr) // 2
        L = arr[:meio]
        R = arr[meio:]

        merge_sort(L, m)
        merge_sort(R, m)

        i = j = k = 0
        while i < len(L) and j < len(R):
            m.comparacoes += 1
            if L[i] <= R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            m.trocas += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
            m.trocas += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
            m.trocas += 1


def quick_sort(arr, m):
    def _quick(low, high):
        if low < high:
            pi = _partition(low, high)
            _quick(low, pi - 1)
            _quick(pi + 1, high)

    def _partition(low, high):
        pivo = arr[high]
        i = low - 1
        for j in range(low, high):
            m.comparacoes += 1
            if arr[j] < pivo:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                m.trocas += 1
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        m.trocas += 1
        return i + 1

    _quick(0, len(arr) - 1)


def heap_sort(arr, m):
    n = len(arr)

    def heapify(n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2
        if l < n:
            m.comparacoes += 1
            if arr[l] > arr[largest]:
                largest = l
        if r < n:
            m.comparacoes += 1
            if arr[r] > arr[largest]:
                largest = r
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            m.trocas += 1
            heapify(n, largest)

    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        m.trocas += 1
        heapify(i, 0)
