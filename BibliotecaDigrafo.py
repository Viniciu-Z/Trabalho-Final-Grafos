from Grafos import Digrafo
import heapq
import random
from collections import deque, defaultdict


def verticesNoDigrafo(digrafo):
    return len(digrafo.vertices)

def arestasNoDigrafo(digrafo):
    arestas = set()
    for vertice in digrafo.vertices:
        for vizinho, peso in digrafo.vertices[vertice]:
            aresta = tuple(sorted((vertice, vizinho)))
            arestas.add(aresta)
    return len(arestas)

def vizinhancaDigrafo(digrafo, vertice):
    vizinhos = []

    for chegando in digrafo.vertices:
        for destino, peso in digrafo.vertices[chegando]:
            if destino == vertice and chegando not in vizinhos:
                vizinhos.append((chegando, peso))

    for destino, peso in digrafo.vertices[vertice]:
        if destino not in vizinhos:
            vizinhos.append((destino, peso))

    return vizinhos

def grauDigrafo(grafo, vertice):
    grau_saida = len(grafo.vertices[vertice])

    grau_entrada = 0
    for origem in grafo.vertices:
        for vizinho, peso in grafo.vertices[origem]:
            if vizinho == vertice:
                grau_entrada += 1
    return grau_entrada + grau_saida


def pesoArestaDigrafo(digrafo, verticeInicial, verticeFinal):
    for destino, peso in digrafo.vertices[verticeInicial]:
        if destino == verticeFinal:
            return peso
    return None

def grausEntrada(digrafo):
    grauEntrada = {}
    for vertice in digrafo.vertices:
        grauEntrada[vertice] = 0

    for vertice in digrafo.vertices:
        for vizinho, peso in digrafo.vertices[vertice]:
            grauEntrada[vizinho] += 1

    return grauEntrada

def maiorGrauDigrafo(digrafo):
    entrada = grausEntrada(digrafo)

    maiorGrau = -1
    verticeMaior = None

    for vertice in digrafo.vertices:
        grauSaida = len(digrafo.vertices[vertice])
        grauTotal = entrada[vertice] + grauSaida

        if grauTotal > maiorGrau:
            maiorGrau = grauTotal
            verticeMaior = vertice

    return verticeMaior, maiorGrau

def menorGrauDigrafo(digrafo):
    entrada = grausEntrada(digrafo)  # calcula só uma vez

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
    ordemDeVisita = []

    while fila:
        inicio = fila.popleft()
        if inicio not in visitados:
            visitados.add(inicio)
            ordemDeVisita.append(inicio)

            for vizinho, peso in digrafo.vertices[inicio]:
                if vizinho not in visitados and vizinho not in fila:
                    distancia[vizinho] = distancia[inicio] + peso
                    ordem[vizinho] = inicio
                    fila.append(vizinho)
    return distancia, ordem, ordemDeVisita

def dfsDigrafo(digrafo, verticeInicial):
    tempo = 0
    visitados = []
    inicio = {}
    fim = {}

    ordem = {}
    for vertice in digrafo.vertices:
        ordem[vertice] = None

    def dfsVisita(vertice):
        nonlocal tempo
        visitados.append(vertice)

        tempo += 1
        inicio[vertice] = tempo

        for vizinho, peso in digrafo.vertices[vertice]:
            if vizinho not in visitados:
                ordem[vizinho] = vertice
                dfsVisita(vizinho)

        tempo += 1
        fim[vertice] = tempo

    dfsVisita(verticeInicial)
    return ordem, inicio, fim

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

import heapq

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

        if vertice in visitados:
            continue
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

    coresTotais = set()

    for vertice in digrafo.vertices:
        for vizinho, _ in digrafo.vertices[vertice]:
            entradas[vizinho].append(vertice)

    for vertice in digrafo.vertices:
        coresUsadas = set()

        for saindo, peso in digrafo.vertices[vertice]:
            if cores[saindo] is not None:
                coresUsadas.add(cores[saindo])

        for entrando in entradas[vertice]:
            if cores[entrando] is not None:
                coresUsadas.add(cores[entrando])

        cor = 1
        while cor in coresUsadas:
            cor += 1

        cores[vertice] = cor
        coresTotais.add(cor)

    return len(coresTotais)