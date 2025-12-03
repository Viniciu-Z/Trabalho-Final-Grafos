from Grafos import Digrafo
from BibliotecaDigrafo import *

digrafo = Digrafo(ponderado=True)

with open("USA-road-d.NY.gr", "r") as arquivo:
    for linha in arquivo:
        if linha.startswith("a"):
            _, x, y, p = linha.split()
            x = int(x)
            y = int(y)
            p = int(p)
            digrafo.adicionarConexoes(x, y, p)

grauMaximo = maiorGrauDigrafo(digrafo)
grauMinimo = menorGrauDigrafo(digrafo)

def caminho10Arestas(digrafo):
    for vertice in digrafo.vertices:
        distancia, ordem, caminho = bfsDigrafo(digrafo, vertice)
        if len(caminho) >= 11:
            return caminho[:11]
    return None

def dfsParaCiclos(digrafo, vertice, visitados, pilha, caminho):
    visitados.add(vertice)
    pilha.add(vertice)
    caminho.append(vertice)

    for vizinho, peso in digrafo.vertices[vertice]:
        if vizinho in pilha:
            idx = caminho.index(vizinho)
            ciclo = caminho[idx:]
            if len(ciclo) >= 5:
                return ciclo
        elif vizinho not in visitados:
            resultado = dfsParaCiclos(digrafo, vizinho, visitados, pilha, caminho)
            if resultado:
                return resultado

    pilha.remove(vertice)
    caminho.pop()
    return None


def ciclo5Arestas(digrafo):
    visitados = set()
    for vertice in digrafo.vertices:
        if vertice not in visitados:
            ciclo = dfsParaCiclos(digrafo, vertice, visitados, set(), [])
            if ciclo:
                return ciclo
    return None

def verticeMaisDistante(digrafo, origem=129):
    distancia, _ = dijkstraDigrafo(digrafo, origem)
    verticeDistante = None
    maiorDistancia = -1

    for vertice, distancia in distancia.items():
        if distancia < float('inf') and distancia > maiorDistancia:
            maiorDistancia = distancia
            verticeDistante = (vertice, distancia)

    return verticeDistante

print(grauMaximo)
print(grauMinimo)

caminho10 = caminho10Arestas(digrafo)
print(f"c) caminho com ≥ 10 arestas: {caminho10}")

ciclo5 = ciclo5Arestas(digrafo)
print(f"d) ciclo com ≥ 5 arestas: {ciclo5}")

vertice_dist, distancia = verticeMaisDistante(digrafo, origem=129)
print(f"e) vertice mais distante de 129: {vertice_dist} com distancia {distancia}")

num_cores = coloracaoDigrafo(digrafo)
print(f"f) quantidade de cores na coloração propria: {num_cores}")