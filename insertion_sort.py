import timeit
from listas import TAMANHOS, gerar_listas, busca_interpolacao

def insertion_sort(lista):
    for i in range(1, len(lista)):
        atual = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > atual:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = atual
    return lista


def ordenar_e_buscar(lista):
    ordenada = insertion_sort(lista.copy())
    alvo = lista[len(lista) // 2]
    return busca_interpolacao(ordenada, alvo)


uniformes, nao_uniformes = gerar_listas()

print("Insertion Sort - dados uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")

print("Insertion Sort - dados não uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")
