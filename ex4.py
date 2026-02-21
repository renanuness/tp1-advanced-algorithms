
class Node:
    def __init__(self, prioridade):
        self.prioridade = prioridade

def define_prioridade(item):
    if item == None:
        return -1
    return item.prioridade


def eh_heap(A, fn_prioridade):
    for indice, valor in enumerate(A):
        if indice > len(A)/2-1:
            break
        if fn_prioridade(valor) < fn_prioridade(filho_esquerda(A,indice)) or fn_prioridade(valor) < fn_prioridade(filho_direita(A,indice)):
            return False

    return True

def filho_esquerda(A, i):
    indice_filho = i * 2 + 1
    if indice_filho < len(A):
        return A[indice_filho]
    return None

def filho_direita(A, i):
    indice_filho = i * 2 + 2
    if indice_filho < len(A):
        return A[indice_filho]
    return None


if __name__ == "__main__":
    heap_a = [98,97,86,63,16,80,36,22]
    heap_b = [98,97,22,63,16,80,36,86]
    heap = [ Node(x) for x in heap_a]

    print("Testando heap 1: Deve retornar True")
    print(eh_heap(heap, define_prioridade))

    heap = [ Node(x) for x in heap_b]
    print("Testando heap 2: Deve retornar False")
    print(eh_heap(heap, define_prioridade))
