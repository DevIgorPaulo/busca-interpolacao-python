# Importa a biblioteca random, utilizada para gerar números aleatórios.
import random


# Define os tamanhos das listas que serão utilizadas nos experimentos.
TAMANHOS = [50, 1000, 10000, 50000, 100000]


# Função responsável por gerar as listas de números aleatórios.
def gerar_listas():

    # Define uma semente para o gerador de números aleatórios.
    # Isso permite reproduzir os mesmos dados em diferentes execuções.
    random.seed(42)

    # Cria um dicionário para armazenar as listas com distribuição uniforme.
    # Cada lista será identificada pelo seu tamanho.
    uniformes = {}

    # Cria um dicionário para armazenar as listas com distribuição
    # não uniforme.
    nao_uniformes = {}

    # Percorre os tamanhos definidos na constante TAMANHOS.
    for n in TAMANHOS:

        # Gera uma lista com n números inteiros aleatórios
        # entre 0 e 10 * n.
        # A distribuição dos valores é uniforme.
        uniformes[n] = [random.randint(0, 10 * n) for _ in range(n)]

    # Percorre novamente os tamanhos definidos.
    for n in TAMANHOS:

        # Gera uma lista com n números utilizando a distribuição
        # exponencial, que produz uma distribuição não uniforme.
        # O expoente 1.5 modifica a distribuição dos valores.
        # int() converte cada resultado para número inteiro.
        nao_uniformes[n] = [int(random.expovariate(1 / n) ** 1.5) for _ in range(n)]

    # Retorna os dois dicionários contendo as listas geradas.
    return uniformes, nao_uniformes


# Função responsável por procurar um valor em uma lista ordenada
# utilizando o algoritmo de busca por interpolação.
def busca_interpolacao(lista, alvo):

    # Define o índice inicial da região de busca.
    baixo = 0

    # Define o índice final da região de busca.
    # len(lista) - 1 representa a última posição da lista.
    alto = len(lista) - 1

    # Continua a busca enquanto:
    # 1. O limite inferior não ultrapassar o superior.
    # 2. O valor procurado estiver dentro do intervalo
    # delimitado pelo primeiro e último elementos.
    while baixo <= alto and lista[baixo] <= alvo <= lista[alto]:

        # Verifica se os valores dos extremos são iguais.
        # Essa condição evita uma divisão por zero na fórmula.
        if lista[alto] == lista[baixo]:

            # Se o único valor possível for igual ao alvo,
            # retorna a posição inicial.
            if lista[baixo] == alvo:

                return baixo

            # Caso contrário, o elemento não foi encontrado.
            return -1

        # Calcula a posição estimada onde o elemento pode estar.
        # A fórmula utiliza o valor procurado e os valores extremos
        # para estimar sua localização na lista.
        pos = baixo + (alvo - lista[baixo]) * (alto - baixo) // (lista[alto] - lista[baixo])

        # Verifica se o elemento encontrado na posição estimada
        # é exatamente igual ao valor procurado.
        if lista[pos] == alvo:

            # Retorna o índice onde o elemento foi encontrado.
            return pos

        # Se o valor da posição estimada for menor que o alvo,
        # significa que devemos procurar na parte direita da lista.
        if lista[pos] < alvo:

            # Atualiza o limite inferior para a posição seguinte.
            baixo = pos + 1

        else:

            # Caso o valor seja maior que o alvo,
            # atualiza o limite superior para a posição anterior.
            alto = pos - 1

    # Retorna -1 caso o elemento não seja encontrado.
    return -1
