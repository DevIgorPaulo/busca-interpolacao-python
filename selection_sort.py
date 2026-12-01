# Importa a biblioteca utilizada para medir o tempo de execução.
import time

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
        ordenada = selection_sort(dados[n].copy())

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
executar("Selection Sort - dados uniformes", uniformes)

# Executa a ordenação e a busca com os dados não uniformes.
executar("Selection Sort - dados não uniformes", nao_uniformes)
