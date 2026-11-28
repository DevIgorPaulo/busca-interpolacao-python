Busca por Interpolação e Algoritmos de Ordenação em Python
Sobre o projeto

Este projeto tem como objetivo implementar e comparar diferentes algoritmos de ordenação em Python, utilizando a Busca por Interpolação para localizar elementos em listas ordenadas.

São utilizados três algoritmos de ordenação:

Insertion Sort;
Selection Sort;
Merge Sort.

O projeto também realiza testes com listas de números aleatórios, considerando duas distribuições diferentes: uniforme e não uniforme.

O principal objetivo é analisar o desempenho dos algoritmos e observar como o tamanho e a distribuição dos dados influenciam o tempo de execução.

Objetivos
Implementar diferentes algoritmos de ordenação.
Implementar o algoritmo de Busca por Interpolação.
Gerar listas com diferentes tamanhos e distribuições.
Medir o tempo de execução de cada algoritmo.
Comparar o desempenho dos algoritmos de ordenação.
Analisar o comportamento dos algoritmos diante de diferentes conjuntos de dados.
Tecnologias utilizadas
Python: linguagem utilizada no desenvolvimento do projeto.
Random: biblioteca utilizada para gerar números aleatórios.
Timeit: biblioteca utilizada para medir o tempo de execução dos algoritmos.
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

Descrição dos arquivos
Arquivo	Descrição
listas.py	Gera as listas de números aleatórios e implementa a Busca por Interpolação.
insertion_sort.py	Implementa o Insertion Sort e realiza os testes de desempenho.
selection_sort.py	Implementa o Selection Sort e realiza os testes de desempenho.
merge_sort.py	Implementa o Merge Sort e realiza os testes de desempenho.
Algoritmos utilizados
1. Insertion Sort

O Insertion Sort é um algoritmo de ordenação que percorre os elementos da lista e insere cada elemento na posição correta em relação aos elementos anteriores.

Seu funcionamento é semelhante à organização de cartas de um baralho na mão.

Complexidade:

Melhor caso: O(n).
Caso médio: O(n²).
Pior caso: O(n²).
2. Selection Sort

O Selection Sort funciona selecionando o menor elemento da parte ainda não ordenada da lista e colocando-o na posição correta.

Esse processo se repete até que todos os elementos estejam ordenados.

Complexidade:

Melhor caso: O(n²).
Caso médio: O(n²).
Pior caso: O(n²).
3. Merge Sort

O Merge Sort utiliza a estratégia de divisão e conquista (Divide and Conquer).

O algoritmo divide a lista em partes menores até que cada parte tenha apenas um elemento. Depois, intercala essas partes de maneira ordenada até formar a lista completa.

Complexidade:

Melhor caso: O(n log n).
Caso médio: O(n log n).
Pior caso: O(n log n).
4. Busca por Interpolação

A Busca por Interpolação é um algoritmo utilizado para encontrar um elemento em uma lista ordenada.

Diferentemente da busca binária, que sempre verifica o elemento central, a busca por interpolação estima a posição do elemento com base nos valores presentes nos extremos da lista.

Complexidade:

Melhor caso: O(1).
Caso médio: O(log log n), considerando dados uniformemente distribuídos.
Pior caso: O(n).
Geração dos dados

O projeto utiliza dois tipos de distribuição para gerar os conjuntos de dados:

Distribuição uniforme:

Os números são gerados utilizando random.randint(), com valores distribuídos dentro de um intervalo definido.

Distribuição não uniforme:

Os números são gerados utilizando random.expovariate(), aplicando uma transformação exponencial aos valores para produzir uma distribuição diferente da uniforme.

Para garantir a reprodução dos mesmos dados durante os testes, é utilizada uma semente fixa com random.seed(42).

Tamanhos das listas

Os algoritmos são testados utilizando listas com as seguintes quantidades de elementos:

Teste	Quantidade de elementos
1	50
2	1.000
3	10.000
4	50.000
5	100.000

Cada algoritmo realiza os testes com listas de distribuição uniforme e não uniforme.

Medição de desempenho

Para medir o tempo de execução, o projeto utiliza a biblioteca timeit do Python.

O tempo é medido durante a execução da função responsável por:

Criar uma cópia da lista original.
Ordenar os elementos utilizando o algoritmo correspondente.
Selecionar um elemento para realizar a busca.
Executar a Busca por Interpolação na lista ordenada.

Os resultados são apresentados em segundos, com seis casas decimais.

Como executar o projeto
Pré-requisitos
Python 3 instalado.
Git instalado (opcional, para clonar o repositório).
1. Clonar o repositório
bash
git clone https://github.com/DevIgorPaulo/busca-interpolacao-python.git

2. Entrar na pasta do projeto
bash
cd busca-interpolacao-python

3. Executar os algoritmos

Para executar o Insertion Sort:

bash
python insertion_sort.py


Para executar o Selection Sort:

bash
python selection_sort.py


Para executar o Merge Sort:

bash
python merge_sort.py


Não é necessário instalar bibliotecas externas, pois o projeto utiliza apenas módulos da biblioteca padrão do Python.

Resultados esperados

Ao executar cada arquivo, serão apresentados os tempos de execução para cada tamanho de lista, separados entre dados uniformes e não uniformes.

Espera-se observar que:

Insertion Sort e Selection Sort apresentam crescimento significativo no tempo de execução conforme o tamanho das listas aumenta.
Merge Sort tende a apresentar melhor desempenho em listas maiores.
A distribuição dos dados pode influenciar o comportamento da Busca por Interpolação.
O desempenho geral depende tanto do algoritmo de ordenação quanto da busca realizada posteriormente.
Considerações finais

O projeto permite compreender, na prática, as diferenças entre algoritmos de ordenação e busca, demonstrando como a escolha de um algoritmo pode influenciar o desempenho de uma aplicação.

A comparação entre Insertion Sort, Selection Sort e Merge Sort evidencia a importância da análise de complexidade computacional, principalmente quando se trabalha com grandes volumes de dados.

Além disso, a utilização da Busca por Interpolação permite observar como a distribuição dos valores pode influenciar a eficiência de um algoritmo de busca.

Desenvolvido em Python.