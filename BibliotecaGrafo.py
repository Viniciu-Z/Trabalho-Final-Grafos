from collections import deque, defaultdict
import heapq, random
from Grafos import Grafo

def verticesNoGrafo(grafo):
    return len(grafo.vertices)  #retorna todos os vertices vizinhos

def arestasNoGrafo(grafo):
    arestas = set() #para não ocorrer repetição
    for vertice in grafo.vertices:
        for vizinho, _ in grafo.vertices[vertice]:  #o peso não será necessario
            aresta = tuple(sorted((vertice, vizinho)))  #coloca a dupla em ordem alfabetica
            arestas.add(aresta)
    return len(arestas) #o tamanho do cojunto é a quantidade de arestas que queremos saber

def vizinhancaGrafo(grafo, vertice):
    return grafo.vertices[vertice]  #retorna todos os vizinhos do vertice, ou seja, sua vizinhança

def grauGrafo(grafo, vertice):
    return len(grafo.vertices[vertice]) #a quantidade de vizinhos conectados é o grau do vertice

def pesoArestaGrafo(grafo, verticeInicial, verticeFinal):
    for destino, peso in grafo.vertices[verticeInicial]:    #verifica todos os vizinhos do vertice
        if destino == verticeFinal: #se um vizinho for o vertice final, retorna o peso
            return peso
    return None

def maiorGrauGrafo(grafo):
    maior = 0 #armazena o valor do maior grau
    verticeMaiorGrau = None #armazena p vertice com o maior grau

    for vertice in grafo.vertices:
        grau = grauGrafo(grafo, vertice) #pegamos o grau do vertice

        if grau > maior: #compara os valores
            maior = grau
            verticeMaiorGrau = vertice

    return (verticeMaiorGrau, maior)

def menorGrauGrafo(grafo):
    menor = float('inf') #colocamos o maior valor, que é o +infinito
    verticeMenorGrau = None

    for vertice in grafo.vertices: #o processo é igual, mas para o menor valor
        grau = grauGrafo(grafo, vertice)

        if grau < menor:
            menor = grau
            verticeMenorGrau = vertice

    return (verticeMenorGrau, menor)

def bfsGrafo(grafo, inicio):
    visitados = [] #armazena os vertices já visitados, começa vazio
    fila = deque([inicio]) #fila para os vertices, começa com o vertice inicial
    distancias = {inicio: 0} #armazena a distancia dos outros vertices do vertice inicial

    ordem = {} #guarda o vertice e seu "pai" -> vertice:pai
    for vertice in grafo.vertices:
        ordem[vertice] = None #começa colocando que o pai dos vertices é None

    while fila: #enquanto ha vertices na fila
        vertice = fila.popleft() # Inicialmente, ninguém tem predecessor

        if vertice not in visitados:
            visitados.append(vertice) #marca o vertice como visitado

            for vizinho, _ in grafo.vertices[vertice]:
                if vizinho not in visitados and vizinho not in fila:
                    distancias[vizinho] = distancias[vertice] + 1 #contamos as arestas
                    ordem[vizinho] = vertice #armazenamos os pais/predecessores
                    fila.append(vizinho)

    return ordem, distancias

def dfsGrafo(grafo, verticeInicial):
    tempo = 0 #contador global de tempo
    visitados = set() #conjunto de vértices visitados
    inicio = {} #Tempo de descoberta
    fim = {} #Tempo de finalização

    ordem = {}
    for vertice in grafo.vertices:
        ordem[vertice] = None

    def dfsVisita(vertice):
        nonlocal tempo #permite alterar a variável tempo externa
        visitados.add(vertice)

        tempo += 1 #incrementa o tempo
        inicio[vertice] = tempo #registra o tempo de descoberta

        for vizinho, peso in grafo.vertices[vertice]:
            if vizinho not in visitados:
                ordem[vizinho] = vertice #define o predecessor
                dfsVisita(vizinho)

        tempo += 1 #incrementa o tempo de finalização
        fim[vertice] = tempo #registra o tempo de término

    dfsVisita(verticeInicial)
    return ordem, inicio, fim  #retorna: predecessores, tempos de entrada e tempos de saída

def bellmanfordGrafo(grafo, inicio):
    distancias = {} #armazena as distancia em pesos entre os vertices e o vertice inicial
    ordem = {} #guarda os predecessores

    for vertice in grafo.vertices:
        distancias[vertice] = float('inf') #todas as distancias, exceto do inicial, começam no valor maximo
        ordem[vertice] = None #os predecessores não existem no inicio

    distancias[inicio] = 0 #o vertice inicial tem a distancia 0

    for _ in range(len(grafo.vertices) - 1): #relaxamento V - 1 das arestas
        for vertice in grafo.vertices:
            for vizinho, peso in grafo.vertices[vertice]:
                if distancias[vertice] + peso < distancias[vizinho]: #se for true, significa que a distancia entre esses vertices é menor
                    distancias[vizinho] = distancias[vertice] + peso #armazenamos esse "caminho mais curto"
                    ordem[vizinho] = vertice

    for vertice in grafo.vertices:
        for vizinho, peso in grafo.vertices[vertice]:
            if distancias[vertice] + peso < distancias[vizinho]: #verifica ciclos negativos
                print("Ciclo negativo")
                return None, None

    return ordem, distancias

def dijkstraGrafo(grafo, inicio):
    heap = [(0, inicio)] #heap para sempre termos o menor valor
    distancias = {}
    ordem = {}
    visitados = set()

    for vertice in grafo.vertices:
        distancias[vertice] = float('inf')
        ordem[vertice] = None
    distancias[inicio] = 0

    while heap:
        distancia, vertice = heapq.heappop(heap) #armazena a distancia e o vertice do menor

        if vertice not in visitados:
            visitados.add(vertice)

            for vizinho, peso in grafo.vertices[vertice]:
                novaDistancia = distancia + peso #distancia ao vizinho = distancia ate o vertice atual + peso
                if novaDistancia < distancias[vizinho]:#se true, o caminho é mais curto
                    distancias[vizinho] = novaDistancia
                    ordem[vizinho] = vertice
                    heapq.heappush(heap, (novaDistancia, vizinho))

    return distancias, ordem

def coloracaoGrafo(grafo):
    cores = {}

    for vertice in grafo.vertices:
        cores[vertice] = None # todos os vértices começam sem cor

    for vertice in grafo.vertices:
        coresUsadas = set() #guarda as cores já usadas pelo vizinhos

        for vizinho, peso in grafo.vertices[vertice]: #verifica as cores dos vizinhos
            if cores[vizinho] is not None: #se o vizinho tiver cor
                coresUsadas.add(cores[vizinho]) #adiciona a cor usada
        cor = 1
        while cor in coresUsadas: #enquanto a cor estiver sendo usada...
            cor += 1

        cores[vertice] = cor

    coresTotais = len(set(cores.values())) #guarda o numero total de cores usadas

    return cores, coresTotais