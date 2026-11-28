Busca por Interpolação e Algoritmos de Ordenação em Python
Sobre o projeto

Este projeto tem como objetivo implementar e comparar diferentes algoritmos de ordenação em Python, utilizando a Busca por Interpolação para localizar elementos em listas ordenadas.

São utilizados três algoritmos de ordenação:

Insertion Sort;
Selection Sort;
Merge Sort.

O projeto realiza testes com listas de números aleatórios, considerando duas distribuições diferentes: uniforme e não uniforme.

Objetivos
Implementar diferentes algoritmos de ordenação.
Implementar o algoritmo de Busca por Interpolação.
Gerar listas com diferentes tamanhos e distribuições.
Medir o tempo de execução de cada algoritmo.
Comparar o desempenho dos algoritmos.
Analisar como a distribuição dos dados influencia os resultados.
Tecnologias utilizadas
Python 3
Biblioteca random
Biblioteca timeit
Estrutura do projeto
text
busca-interpolacao-python/
│
├── insertion_sort.py
├── listas.py
├── merge_sort.py
├── selection_sort.py
├── .gitignore
└── .gitattributes

Arquivos do projeto
Arquivo	Descrição
listas.py	Gera as listas aleatórias e implementa a Busca por Interpolação.
insertion_sort.py	Implementa o Insertion Sort e mede seu desempenho.
selection_sort.py	Implementa o Selection Sort e mede seu desempenho.
merge_sort.py	Implementa o Merge Sort e mede seu desempenho.
Algoritmos utilizados
Insertion Sort

Percorre a lista e insere cada elemento na posição correta em relação aos elementos anteriores.

Complexidade:

Melhor caso: O(n).
Caso médio: O(n²).
Pior caso: O(n²).
Selection Sort

Seleciona o menor elemento da parte não ordenada da lista e o coloca na posição correta.

Complexidade:

Melhor caso: O(n²).
Caso médio: O(n²).
Pior caso: O(n²).
Merge Sort

Utiliza a estratégia de divisão e conquista (Divide and Conquer), dividindo a lista em partes menores e posteriormente juntando os elementos de forma ordenada.

Complexidade:

Melhor caso: O(n log n).
Caso médio: O(n log n).
Pior caso: O(n log n).
Busca por Interpolação

Algoritmo de busca que estima a posição de um elemento em uma lista ordenada com base nos valores presentes nos extremos.

Complexidade:

Melhor caso: O(1).
Caso médio: O(log log n), considerando dados uniformemente distribuídos.
Pior caso: O(n).
Geração dos dados

O projeto utiliza dois tipos de distribuição:

Uniforme: utiliza random.randint() para gerar números inteiros aleatórios.
Não uniforme: utiliza random.expovariate() com uma transformação exponencial para gerar números com outra distribuição.

É utilizada a semente random.seed(42) para garantir a reprodutibilidade dos dados.

Tamanhos das listas

Os testes são realizados com os seguintes tamanhos:

Teste	Quantidade de elementos
1	50
2	1.000
3	10.000
4	50.000
5	100.000

Cada algoritmo é testado com listas de distribuição uniforme e não uniforme.

Medição de desempenho

A biblioteca timeit é utilizada para medir o tempo de execução.

O processo consiste em:

Criar uma cópia da lista original.
Ordenar a lista utilizando o algoritmo correspondente.
Selecionar um elemento para realizar a busca.
Executar a Busca por Interpolação na lista ordenada.
Registrar o tempo total de execução.

Os resultados são apresentados em segundos, com seis casas decimais.

Como executar o projeto
Pré-requisitos
Python 3 instalado.
Git instalado (opcional).
Clonar o repositório
bash
git clone https://github.com/DevIgorPaulo/busca-interpolacao-python.git

Acessar a pasta
bash
cd busca-interpolacao-python

Executar os algoritmos

Insertion Sort:

bash
python insertion_sort.py


Selection Sort:

bash
python selection_sort.py


Merge Sort:

bash
python merge_sort.py


Não é necessário instalar bibliotecas externas, pois o projeto utiliza apenas módulos da biblioteca padrão do Python.

Resultados esperados

Espera-se observar que:

Insertion Sort e Selection Sort apresentam crescimento significativo no tempo de execução para listas maiores.
Merge Sort tende a apresentar melhor desempenho em grandes volumes de dados.
A distribuição dos valores influencia o desempenho da Busca por Interpolação.
O tempo total depende tanto da ordenação quanto da busca.
Considerações finais

O projeto permite compreender, na prática, as diferenças entre algoritmos de ordenação e busca, demonstrando como a escolha de um algoritmo influencia o desempenho de uma aplicação.

A comparação entre Insertion Sort, Selection Sort e Merge Sort evidencia a importância da análise de complexidade computacional, especialmente ao trabalhar com grandes volumes de dados.

Além disso, a utilização da Busca por Interpolação permite analisar como a distribuição dos valores pode influenciar a eficiência de um algoritmo de busca.

Desenvolvido em Python.