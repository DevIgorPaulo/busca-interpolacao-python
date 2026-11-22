import random

TAMANHOS = [50, 1000, 10000, 50000, 100000]

def gerar_listas():
    random.seed(42)
    uniformes = {}
    nao_uniformes = {}
    for n in TAMANHOS:
        uniformes[n] = [random.randint(0, 10 * n) for _ in range(n)]
    for n in TAMANHOS:
        nao_uniformes[n] = [int(random.expovariate(1 / n) ** 1.5) for _ in range(n)]
    return uniformes, nao_uniformes


def busca_interpolacao(lista, alvo):
    baixo = 0
    alto = len(lista) - 1
    while baixo <= alto and lista[baixo] <= alvo <= lista[alto]:
        if lista[alto] == lista[baixo]:
            if lista[baixo] == alvo:
                return baixo
            return -1
        pos = baixo + (alvo - lista[baixo]) * (alto - baixo) // (lista[alto] - lista[baixo])
        if lista[pos] == alvo:
            return pos
        if lista[pos] < alvo:
            baixo = pos + 1
        else:
            alto = pos - 1
    return -1
