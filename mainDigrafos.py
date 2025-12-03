from Grafos import Digrafo
from BibliotecaDigrafo import *

digrafo = Digrafo(ponderado=True)

digrafo.adicionarConexoes('A', 'B', 11)
digrafo.adicionarConexoes('A', 'C', 18)
digrafo.adicionarConexoes('A', 'D', 20)
digrafo.adicionarConexoes('A', 'F', 12)
digrafo.adicionarConexoes('B', 'C', 9)
digrafo.adicionarConexoes('B', 'D', 8)
digrafo.adicionarConexoes('B', 'E', 7.5)
digrafo.adicionarConexoes('C', 'D', 7)
digrafo.adicionarConexoes('C', 'F', 8.5)
digrafo.adicionarConexoes('D', 'E', 10)
digrafo.adicionarConexoes('E', 'F', 5)

digrafo.mostrarGrafo()

def dados(digrafo):
    verticeTeste = str(input('Digite o vertice para Teste: '))
    quantidadeDeVertices = verticesNoDigrafo(digrafo)
    quantidadeDeArestas = arestasNoDigrafo(digrafo)
    vizinhanca = vizinhancaDigrafo(digrafo, verticeTeste)
    grau = grauDigrafo(digrafo, verticeTeste)
    verticeFinal = str(input('Digite o vertice para Peso da aresta: '))
    pesoDaAresta = pesoArestaDigrafo(digrafo, verticeTeste, verticeFinal)
    maiorGrau = maiorGrauDigrafo(digrafo)
    menorGrau = menorGrauDigrafo(digrafo)

    print(f"Quantidade de vertices no grafo: {quantidadeDeVertices}\n"
          f"quantidade de Arestas no grafo: {quantidadeDeArestas}\n"
          f"vizinhos do vertice {verticeTeste}: {vizinhanca}\n"
          f"grau do vertice {verticeTeste}: {grau}\n"
          f"peso da Aresta {verticeTeste} - {verticeFinal}: {pesoDaAresta}\n"
          f"maior grau no Grafo: {maiorGrau}\n"
          f"menor grau no Grafo: {menorGrau}")

def buscaEmLargura(digrafo):
    vertice = str(input('Digite o vertice Inicial para buscar em Largura: '))
    ordem, distancias, ordemVisita = bfsDigrafo(digrafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n"
          f"ordem da visita: {ordemVisita}\n")

def buscaEmProfundidade(digrafo):
    vertice = str(input('Digite o vertice Inicial para buscar em Profundidade: '))
    ordem, inicio, fim = dfsDigrafo(digrafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"tempo de inicio: {inicio}\n"
          f"tempo de termino {fim}")

def bellmanford(digrafo):
    vertice = str(input('Digite o vertice Inicial para o algoritmo de BellmanFord: '))
    ordem, distancias = bellmanfordDigrafo(digrafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n")

def dijkstra(digrafo):
    vertice = str(input('Digite o vertice Inicial para o algoritmo de Dijkstra: '))
    ordem, distancias = dijkstraDigrafo(digrafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n")

def coloracao(digrafo):
    print("Colorindo o grafo...")
    cores = coloracaoDigrafo(digrafo)
    print(f"cores: {cores}\n")

#dados(digrafo)
#buscaEmLargura(digrafo)
#buscaEmProfundidade(digrafo)
#bellmanford(digrafo)
#dijkstra(digrafo)
#coloracao(digrafo)