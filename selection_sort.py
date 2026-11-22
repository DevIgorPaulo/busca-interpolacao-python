import timeit
from listas import TAMANHOS, gerar_listas, busca_interpolacao

def selection_sort(lista):
    n = len(lista)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
    return lista


def ordenar_e_buscar(lista):
    ordenada = selection_sort(lista.copy())
    alvo = lista[len(lista) // 2]
    return busca_interpolacao(ordenada, alvo)


uniformes, nao_uniformes = gerar_listas()

print("Selection Sort - dados uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")

print("Selection Sort - dados não uniformes")
for n in TAMANHOS:
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)
    print(f"{n} elementos: {tempo:.6f} s")
