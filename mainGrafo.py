from Grafos import Grafo
from BibliotecaGrafo import *

grafo = Grafo(ponderado=True)

grafo.adicionarConexoes('A', 'B', 11)
grafo.adicionarConexoes('A', 'C', 18)
grafo.adicionarConexoes('A', 'D', 20)
grafo.adicionarConexoes('A', 'F', 12)
grafo.adicionarConexoes('B', 'C', 9)
grafo.adicionarConexoes('B', 'D', 8)
grafo.adicionarConexoes('B', 'E', 7.5)
grafo.adicionarConexoes('C', 'D', 7)
grafo.adicionarConexoes('C', 'F', 8.5)
grafo.adicionarConexoes('D', 'E', 10)
grafo.adicionarConexoes('E', 'F', 5)

grafo.mostrarGrafo()

def dados(grafo):
    verticeTeste = str(input('Digite o vertice para Teste: '))
    quantidadeDeVertices = verticesNoGrafo(grafo)
    quantidadeDeArestas = arestasNoGrafo(grafo)
    vizinhanca = vizinhancaGrafo(grafo, verticeTeste)
    grau = grauGrafo(grafo, verticeTeste)
    verticeFinal = str(input('Digite o vertice para Peso da aresta: '))
    pesoDaAresta = pesoArestaGrafo(grafo, verticeTeste, verticeFinal)
    maiorGrau = maiorGrauGrafo(grafo)
    menorGrau = menorGrauGrafo(grafo)

    print(f"Quantidade de vertices no grafo: {quantidadeDeVertices}\n"
          f"quantidade de Arestas no grafo: {quantidadeDeArestas}\n"
          f"vizinhos do vertice {verticeTeste}: {vizinhanca}\n"
          f"grau do vertice {verticeTeste}: {grau}\n"
          f"peso da Aresta {verticeTeste} - {verticeFinal}: {pesoDaAresta}\n"
          f"maior grau no Grafo: {maiorGrau}\n"
          f"menor grau no Grafo: {menorGrau}")

def buscaEmLargura(grafo):
    vertice = str(input('Digite o vertice Inicial para buscar em Largura: '))
    ordem, distancias = bfsGrafo(grafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n")

def buscaEmProfundidade(grafo):
    vertice = str(input('Digite o vertice Inicial para buscar em Profundidade: '))
    ordem, inicio, fim = dfsGrafo(grafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"tempo de inicio: {inicio}\n"
          f"tempo de termino {fim}")

def bellmanford(grafo):
    vertice = str(input('Digite o vertice Inicial para o algoritmo de BellmanFord: '))
    ordem, distancias = bellmanfordGrafo(grafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n")

def dijkstra(grafo):
    vertice = str(input('Digite o vertice Inicial para o algoritmo de Dijkstra: '))
    ordem, distancias = dijkstraGrafo(grafo, vertice)
    print(f"ordem do grafo: {ordem}\n"
          f"distancias da grafo: {distancias}\n")

def coloracao(grafo):
    print("Colorindo o grafo...")
    cores, total = coloracaoGrafo(grafo)
    print(f"cores: {cores}\n"
          f"total de cores: {total}\n")

#dados(grafo)
#buscaEmLargura(grafo)
#buscaEmProfundidade(grafo)
#bellmanford(grafo)
#dijkstra(grafo)
coloracao(grafo)
