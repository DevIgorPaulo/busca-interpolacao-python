# Importa a biblioteca responsável por medir o tempo de execução.
import timeit

# Importa do arquivo listas.py:
# TAMANHOS: tamanhos das listas que serão utilizadas nos testes.
# gerar_listas: função que cria as listas de números.
# busca_interpolacao: função que realiza a busca por interpolação.
from listas import TAMANHOS, gerar_listas, busca_interpolacao


# Função responsável por ordenar uma lista utilizando Insertion Sort.
def insertion_sort(lista):

    # Percorre a lista a partir do segundo elemento,
    # pois o primeiro elemento é considerado inicialmente ordenado.
    for i in range(1, len(lista)):

        # Armazena o elemento atual que será colocado na posição correta.
        atual = lista[i]

        # Define a posição do elemento imediatamente anterior ao atual.
        j = i - 1

        # Enquanto não chegar ao início da lista e o elemento anterior
        # for maior que o elemento atual, continua deslocando os elementos.
        while j >= 0 and lista[j] > atual:

            # Desloca o elemento maior uma posição para a direita.
            lista[j + 1] = lista[j]

            # Retrocede uma posição para continuar verificando.
            j -= 1

        # Insere o elemento atual na posição correta.
        lista[j + 1] = atual

    # Retorna a lista completamente ordenada.
    return lista


# Função responsável por ordenar a lista e realizar uma busca.
def ordenar_e_buscar(lista):

    # Cria uma cópia da lista original e ordena essa cópia.
    # Isso evita modificar a lista original utilizada nos testes.
    ordenada = insertion_sort(lista.copy())

    # Seleciona como elemento de busca o valor que está no meio
    # da lista original.
    alvo = lista[len(lista) // 2]

    # Realiza a busca por interpolação na lista ordenada
    # e retorna a posição encontrada ou -1 caso não encontre.
    return busca_interpolacao(ordenada, alvo)


# Gera duas categorias de listas:
# uniformes: números distribuídos de maneira uniforme.
# nao_uniformes: números distribuídos de maneira não uniforme.
uniformes, nao_uniformes = gerar_listas()


# Exibe o título dos testes realizados com dados uniformes.
print("Insertion Sort - dados uniformes")

# Percorre todos os tamanhos de listas definidos em TAMANHOS.
for n in TAMANHOS:

    # Mede quanto tempo a função ordenar_e_buscar demora para executar.
    # number=1 indica que a operação será executada uma vez.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo de execução.
    # :.6f limita a apresentação do tempo a seis casas decimais.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe o título dos testes realizados com dados não uniformes.
print("Insertion Sort - dados não uniformes")

# Percorre todos os tamanhos de listas definidos em TAMANHOS.
for n in TAMANHOS:

    # Mede o tempo necessário para ordenar e buscar
    # um elemento nas listas com distribuição não uniforme.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo de execução.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe os elementos encontrados nas listas uniformes.
print("Elementos encontrados - dados uniformes")

for n in TAMANHOS:

    # Define o elemento que será procurado.
    alvo = uniformes[n][len(uniformes[n]) // 2]

    # Ordena a lista e realiza a busca por interpolação.
    ordenada = insertion_sort(uniformes[n].copy())
    indice = busca_interpolacao(ordenada, alvo)

    # Exibe o elemento encontrado.
    if indice != -1:
        print(f"{n} elementos: alvo encontrado = {ordenada[indice]}")
    else:
        print(f"{n} elementos: alvo não encontrado")


# Exibe os elementos encontrados nas listas não uniformes.
print("Elementos encontrados - dados não uniformes")

for n in TAMANHOS:

    # Define o elemento que será procurado.
    alvo = nao_uniformes[n][len(nao_uniformes[n]) // 2]

    # Ordena a lista e realiza a busca por interpolação.
    ordenada = insertion_sort(nao_uniformes[n].copy())
    indice = busca_interpolacao(ordenada, alvo)

    # Exibe o elemento encontrado.
    if indice != -1:
        print(f"{n} elementos: alvo encontrado = {ordenada[indice]}")
    else:
        print(f"{n} elementos: alvo não encontrado")
