# Importa a biblioteca responsável por medir o tempo de execução.
import time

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

        # Ordena uma cópia da lista para preservar a lista original.
        ordenada = insertion_sort(dados[n].copy())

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
executar("Insertion Sort - dados uniformes", uniformes)

# Executa a ordenação e a busca com os dados não uniformes.
executar("Insertion Sort - dados não uniformes", nao_uniformes)
