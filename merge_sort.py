# Importa a biblioteca utilizada para medir o tempo de execução.
import timeit

# Importa os tamanhos, a função de geração de listas
# e o algoritmo de busca por interpolação.
from listas import TAMANHOS, gerar_listas, busca_interpolacao


# Função responsável por ordenar uma lista utilizando Merge Sort.
def merge_sort(lista):

    # Verifica se a lista possui zero ou apenas um elemento.
    # Nesse caso, ela já está ordenada e pode ser retornada.
    if len(lista) <= 1:

        return lista

    # Calcula o índice do meio da lista utilizando divisão inteira.
    meio = len(lista) // 2

    # Divide a lista em duas partes:
    # esquerda recebe os elementos anteriores ao meio.
    # A função é chamada novamente para ordenar essa parte.
    esquerda = merge_sort(lista[:meio])

    # direita recebe os elementos a partir do meio.
    # A função também é chamada recursivamente para ordenar essa parte.
    direita = merge_sort(lista[meio:])

    # Cria uma lista vazia que armazenará os elementos ordenados.
    resultado = []

    # Inicializa o índice utilizado para percorrer a lista esquerda.
    i = 0

    # Inicializa o índice utilizado para percorrer a lista direita.
    j = 0

    # Percorre as duas listas enquanto ainda existirem elementos
    # disponíveis em ambas.
    while i < len(esquerda) and j < len(direita):

        # Compara os elementos atuais das duas listas.
        # Se o elemento da esquerda for menor ou igual,
        # ele deverá ser inserido primeiro no resultado.
        if esquerda[i] <= direita[j]:

            # Adiciona o elemento da esquerda ao resultado.
            resultado.append(esquerda[i])

            # Avança para o próximo elemento da lista esquerda.
            i += 1

        else:

            # Caso o elemento da direita seja menor,
            # adiciona esse elemento ao resultado.
            resultado.append(direita[j])

            # Avança para o próximo elemento da lista direita.
            j += 1

    # Adiciona ao resultado os elementos restantes da lista esquerda,
    # caso ainda existam elementos que não foram utilizados.
    resultado.extend(esquerda[i:])

    # Adiciona ao resultado os elementos restantes da lista direita,
    # caso ainda existam elementos que não foram utilizados.
    resultado.extend(direita[j:])

    # Retorna a lista completamente ordenada.
    return resultado


# Função responsável por ordenar a lista e realizar uma busca.
def ordenar_e_buscar(lista):

    # Ordena a lista utilizando o algoritmo Merge Sort.
    ordenada = merge_sort(lista)

    # Seleciona o elemento localizado no meio da lista original
    # para utilizá-lo como valor de busca.
    alvo = lista[len(lista) // 2]

    # Executa a busca por interpolação na lista ordenada.
    # Retorna a posição encontrada ou -1.
    return busca_interpolacao(ordenada, alvo)


# Gera as listas com distribuição uniforme e não uniforme.
uniformes, nao_uniformes = gerar_listas()


# Exibe o título dos testes com dados uniformes.
print("Merge Sort - dados uniformes")

# Percorre os tamanhos das listas definidos no arquivo listas.py.
for n in TAMANHOS:

    # Mede o tempo de execução da ordenação seguida da busca.
    # number=1 determina que a operação será executada uma vez.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo gasto.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe o título dos testes com dados não uniformes.
print("Merge Sort - dados não uniformes")

# Percorre novamente todos os tamanhos de listas.
for n in TAMANHOS:

    # Mede o tempo necessário para ordenar e buscar
    # nas listas com distribuição não uniforme.
    tempo = timeit.timeit(lambda: ordenar_e_buscar(nao_uniformes[n]), number=1)

    # Exibe a quantidade de elementos e o tempo gasto.
    print(f"{n} elementos: {tempo:.6f} s")


# Exibe os elementos encontrados nas listas uniformes.
print("Elementos encontrados - dados uniformes")

for n in TAMANHOS:

    # Define o elemento que será procurado.
    alvo = uniformes[n][len(uniformes[n]) // 2]

    # Ordena a lista e realiza a busca por interpolação.
    ordenada = merge_sort(uniformes[n])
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
    ordenada = merge_sort(nao_uniformes[n])
    indice = busca_interpolacao(ordenada, alvo)

    # Exibe o elemento encontrado.
    if indice != -1:
        print(f"{n} elementos: alvo encontrado = {ordenada[indice]}")
    else:
        print(f"{n} elementos: alvo não encontrado")
