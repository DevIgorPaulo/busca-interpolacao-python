# Importa a biblioteca utilizada para medir o tempo de execução.
import timeit

# Importa os tamanhos das listas, a função de geração dos dados
# e a função de busca por interpolação.
from listas import TAMANHOS, gerar_listas, busca_interpolacao


# Função responsável por ordenar uma lista utilizando Selection Sort.
def selection_sort(lista):

    # Armazena a quantidade de elementos existentes na lista.
    n = len(lista)

    # Percorre a lista até a penúltima posição.
    # Cada repetição define a posição correta de um elemento.
    for i in range(n - 1):

        # Considera inicialmente que o elemento da posição atual
        # é o menor elemento da parte ainda não ordenada.
        menor = i

        # Percorre os elementos seguintes para encontrar
        # aquele que possui o menor valor.
        for j in range(i + 1, n):

            # Compara o elemento atual com o menor encontrado até agora.
            if lista[j] < lista[menor]:

                # Se encontrar um valor menor, atualiza o índice
                # que representa a posição do menor elemento.
                menor = j

        # Troca o elemento da posição atual pelo menor elemento encontrado.
        # A troca acontece utilizando atribuição simultânea do Python.
        lista[i], lista[menor] = lista[menor], lista[i]

    # Retorna a lista ordenada.
    return lista


# Função responsável por ordenar a lista e realizar uma busca.
def ordenar_e_buscar(lista):

    # Cria uma cópia da lista original e realiza a ordenação.
    # Assim, a lista original permanece preservada.
    ordenada = selection_sort(lista.copy())

    # Seleciona o elemento localizado no meio da lista original.
    # Esse valor será utilizado como alvo da busca.
    alvo = lista[len(lista) // 2]

    # Executa a busca por interpolação na lista ordenada.
    # Retorna a posição do elemento ou -1 caso não seja encontrado.
    return busca_interpolacao(ordenada, alvo)


# Gera as listas com distribuição uniforme e não uniforme.
uniformes, nao_uniformes = gerar_listas()


# Exibe o título dos testes realizados com dados uniformes.
print("Selection Sort - dados uniformes")

# Percorre todos os tamanhos de listas definidos.
for n in TAMANHOS:

    # Mede o tempo necessário para ordenar a lista
    # e realizar a busca por interpolação.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo de execução.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe o título dos testes realizados com dados não uniformes.
print("Selection Sort - dados não uniformes")

# Percorre todos os tamanhos de listas definidos.
for n in TAMANHOS:

    # Mede o tempo de execução utilizando listas não uniformes.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo de execução.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe os elementos encontrados nas listas uniformes.
print("Elementos encontrados - dados uniformes")

for n in TAMANHOS:

    # Define o elemento que será procurado.
    alvo = uniformes[n][len(uniformes[n]) // 2]

    # Ordena a lista e realiza a busca por interpolação.
    ordenada = selection_sort(uniformes[n].copy())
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
    ordenada = selection_sort(nao_uniformes[n].copy())
    indice = busca_interpolacao(ordenada, alvo)

    # Exibe o elemento encontrado.
    if indice != -1:
        print(f"{n} elementos: alvo encontrado = {ordenada[indice]}")
    else:
        print(f"{n} elementos: alvo não encontrado")
