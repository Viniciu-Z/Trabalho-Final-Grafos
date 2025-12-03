from collections import deque
from Grafos import Digrafo
import heapq
import random

#funciona de maneira semelhante a do grafo
def verticesNoDigrafo(digrafo):
    return len(digrafo.vertices)

#funciona de maneira semelhante a do grafo
def arestasNoDigrafo(digrafo):
    arestas = set()
    for vertice in digrafo.vertices:
        for vizinho, peso in digrafo.vertices[vertice]:
            aresta = tuple(sorted((vertice, vizinho)))
            arestas.add(aresta)
    return len(arestas)

def vizinhancaDigrafo(digrafo, vertice):
    vizinhos = set()

    # aqui verificamos os vizinhos com arestas apontadas ao vertice
    for chegando in digrafo.vertices:
        for destino, peso in digrafo.vertices[chegando]:
            if destino == vertice and chegando not in vizinhos:
                vizinhos.add((chegando, peso))

    # aqui verificamos os vizinhos apontados por uma aresta do vertice
    for destino, peso in digrafo.vertices[vertice]:
        if destino not in vizinhos:
            vizinhos.add((destino, peso))

    return vizinhos

def grauDigrafo(grafo, vertice):
    grau_saida = len(grafo.vertices[vertice]) #grau de vizinhos apontados pelo vertice

    #obtem o grau de vizinhos que apontam para o vertice
    grau_entrada = 0
    for origem in grafo.vertices:
        for vizinho, peso in grafo.vertices[origem]:
            if vizinho == vertice:
                grau_entrada += 1
    return grau_entrada + grau_saida

#funciona de maneira semelhante a do grafo
def pesoArestaDigrafo(digrafo, verticeInicial, verticeFinal):
    for destino, peso in digrafo.vertices[verticeInicial]:
        if destino == verticeFinal:
            return peso
    return None


def grausEntrada(digrafo):
    grauEntrada = {}
    for vertice in digrafo.vertices:
        grauEntrada[vertice] = 0

    #calcula o grau com arestas apontando para o vertice
    for vertice in digrafo.vertices:
        for vizinho, peso in digrafo.vertices[vertice]:
            grauEntrada[vizinho] += 1

    return grauEntrada

def maiorGrauDigrafo(digrafo):
    entrada = grausEntrada(digrafo) #calcula o grau de entrada de cada vértice

    maiorGrau = 0
    verticeMaior = None

    for vertice in digrafo.vertices:
        grauSaida = len(digrafo.vertices[vertice])
        grauTotal = entrada[vertice] + grauSaida #grau total = entrada + saída

        if grauTotal > maiorGrau:
            maiorGrau = grauTotal
            verticeMaior = vertice

    return verticeMaior, maiorGrau

def menorGrauDigrafo(digrafo):
    entrada = grausEntrada(digrafo)

    menorGrau = float('inf')
    verticeMenor = None

    for vertice in digrafo.vertices:
        grauSaida = len(digrafo.vertices[vertice])
        grauTotal = grauSaida + entrada[vertice]

        if grauTotal < menorGrau:
            menorGrau = grauTotal
            verticeMenor = vertice

    return verticeMenor, menorGrau

def bfsDigrafo(digrafo, inicio):
    visitados = set()
    fila = deque([inicio])
    distancia = {inicio: 0}
    ordem = {}
    ordemDeVisita = [] #necessario para o caminho com mais de 10 arestas

    while fila:
        inicio = fila.popleft()

        if inicio not in visitados:
            visitados.add(inicio)
            ordemDeVisita.append(inicio)# montando o caminho...

            for vizinho, peso in digrafo.vertices[inicio]:
                if vizinho not in visitados and vizinho not in fila:
                    distancia[vizinho] = distancia[inicio] + 1
                    ordem[vizinho] = inicio
                    fila.append(vizinho)

    return distancia, ordem, ordemDeVisita

#funciona de maneira semelhante a do grafo
def dfsDigrafo(digrafo, verticeInicial):
    tempo = 0
    visitados = set()
    inicio = {}
    fim = {}

    ordem = {}
    for vertice in digrafo.vertices:
        ordem[vertice] = None

    def dfsVisita(vertice):
        nonlocal tempo
        visitados.add(vertice)

        tempo += 1
        inicio[vertice] = tempo

        for vizinho, _ in digrafo.vertices[vertice]:
            if vizinho not in visitados:
                ordem[vizinho] = vertice
                dfsVisita(vizinho)

        tempo += 1
        fim[vertice] = tempo

    dfsVisita(verticeInicial)

    return ordem, inicio, fim

#funciona de maneira semelhante a do grafo
def bellmanfordDigrafo(digrafo, inicio):
    distancias = {}
    ordem = {}

    for vertice in digrafo.vertices:
        distancias[vertice] = float('inf')
        ordem[vertice] = None

    distancias[inicio] = 0

    for _ in range(len(digrafo.vertices) - 1):
        for vertice in digrafo.vertices:
            for vizinho, peso in digrafo.vertices[vertice]:
                if distancias[vertice] + peso < distancias[vizinho]:
                    distancias[vizinho] = distancias[vertice] + peso
                    ordem[vizinho] = vertice

    for vertice in digrafo.vertices:
        for vizinho, peso in digrafo.vertices[vertice]:
            if distancias[vertice] + peso < distancias[vizinho]:
                print("Ciclo negativo")
                return None, None

    return ordem, distancias

#funciona de maneira semelhante a do grafo
def dijkstraDigrafo(digrafo, inicio):
    heap = [(0, inicio)]
    distancias = {}
    ordem = {}
    visitados = set()

    for vertice in digrafo.vertices:
        distancias[vertice] = float('inf')
        ordem[vertice] = None
    distancias[inicio] = 0

    while heap:
        distancia, vertice = heapq.heappop(heap)

        if vertice not in visitados:
            visitados.add(vertice)

            for vizinho, peso in digrafo.vertices[vertice]:
                novaDistancia = distancia + peso
                if novaDistancia < distancias[vizinho]:
                    distancias[vizinho] = novaDistancia
                    ordem[vizinho] = vertice
                    heapq.heappush(heap, (novaDistancia, vizinho))

    return distancias, ordem

def coloracaoDigrafo(digrafo):
    cores = {}
    entradas = {}

    for vertices in digrafo.vertices:
        cores[vertices] = None
        entradas[vertices] = []

    coresTotais = set() #conjunto para contar quantas cores diferentes foram usadas

    # Preenche o dicionário entradas com os vértices que apontam para cada vértice
    for vertice in digrafo.vertices:
        for vizinho, _ in digrafo.vertices[vertice]:
            entradas[vizinho].append(vertice)

    for vertice in digrafo.vertices:
        coresUsadas = set()

        # Verifica as cores dos vizinhos que saem do vértice
        for saindo, peso in digrafo.vertices[vertice]:
            if cores[saindo] is not None:
                coresUsadas.add(cores[saindo])

        # Verifica as cores dos vizinhos que entram no vértice
        for entrando in entradas[vertice]:
            if cores[entrando] is not None:
                coresUsadas.add(cores[entrando])

        cor = 1
        while cor in coresUsadas:
            cor += 1

        cores[vertice] = cor
        coresTotais.add(cor)

    return cores, len(coresTotais)