import timeit
from listas import TAMANHOS, gerar_listas, busca_interpolacao

def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio])
    direita = merge_sort(lista[meio:])
    resultado = []
    i = 0
    j = 0
    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


def ordenar_e_buscar(lista):
    ordenada = merge_sort(lista)
    alvo = lista[len(lista) // 2]
    return busca_interpolacao(ordenada, alvo)


uniformes, nao_uniformes = gerar_listas()

print("Merge Sort - dados uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")

print("Merge Sort - dados não uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")
