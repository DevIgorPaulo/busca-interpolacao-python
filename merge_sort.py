# Importa a biblioteca utilizada para medir o tempo de execução.
import time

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


# Função responsável por ordenar as listas de um tipo de dado,
# exibir o tempo da ordenação e, em seguida, realizar a busca
# por interpolação na lista ordenada.
def executar(titulo, dados):

    # Exibe o título dos testes.
    print(titulo)

    # Percorre todos os tamanhos de listas definidos em TAMANHOS.
    for n in TAMANHOS:

        # Marca o instante de início da ordenação.
        inicio = time.perf_counter()

        # Ordena a lista. O Merge Sort retorna uma nova lista,
        # então a lista original não é alterada.
        ordenada = merge_sort(dados[n])

        # Calcula o tempo gasto na ordenação.
        tempo = time.perf_counter() - inicio

        # Exibe a quantidade de elementos e o tempo da ordenação.
        # :.6f limita a apresentação do tempo a seis casas decimais.
        print(f"{n} elementos: {tempo:.6f} s")

        # Seleciona como alvo o valor que está na posição 6 da lista original.
        # Como todas as listas têm pelo menos 50 elementos, essa posição sempre existe.
        alvo = dados[n][6]

        # Marca o instante de início da busca.
        inicio = time.perf_counter()

        # Realiza a busca por interpolação na lista ordenada.
        # Retorna a posição encontrada ou -1 caso não encontre.
        posicao = busca_interpolacao(ordenada, alvo)

        # Calcula o tempo gasto na busca.
        tempo = time.perf_counter() - inicio

        # Exibe o valor procurado, a posição encontrada e o tempo da busca.
        print(f"  busca por interpolação: alvo {alvo} na posição {posicao} - {tempo:.6f} s")


# Gera duas categorias de listas:
# uniformes: números distribuídos de maneira uniforme.
# nao_uniformes: números distribuídos de maneira não uniforme.
uniformes, nao_uniformes = gerar_listas()

# Executa a ordenação e a busca com os dados uniformes.
executar("Merge Sort - dados uniformes", uniformes)

# Executa a ordenação e a busca com os dados não uniformes.
executar("Merge Sort - dados não uniformes", nao_uniformes)
