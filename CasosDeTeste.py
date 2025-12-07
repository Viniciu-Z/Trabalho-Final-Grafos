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

grauMaximo = maiorGrauDigrafo(digrafo) #calcula o vértice com maior grau total
grauMinimo = menorGrauDigrafo(digrafo) #calcula o vértice com menor grau total

def caminho10Arestas(digrafo):
    for vertice in digrafo.vertices:
        _, _, caminho = bfsDigrafo(digrafo, vertice) #executa BFS e recebe o caminho percorrido
        if len(caminho) >= 11: #caminho com 11 vértices, então há 10 arestas
            return caminho[:11] #retorna apenas os primeiros 11 vértices
    return None

def dfsParaCiclos(digrafo, vertice, visitados, pilha, caminho):
    visitados.add(vertice)
    pilha.add(vertice)#sdiciona à pilha de recursão usada para detectar ciclos
    caminho.append(vertice)

    for vizinho, peso in digrafo.vertices[vertice]:
        if vizinho in pilha:
            #encontramos um ciclo
            idx = caminho.index(vizinho)
            ciclo = caminho[idx:]
            if len(ciclo) >= 5:
                return ciclo
        #ainda não visitado, continua DFS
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
            #procura um ciclo usando DFS
            ciclo = dfsParaCiclos(digrafo, vertice, visitados, set(), [])
            if ciclo:
                return ciclo #retorna ciclo encontrado
    return None

def verticeMaisDistante(digrafo, origem=129):
    distancia, _ = dijkstraDigrafo(digrafo, origem)#'distancia' é um dicionário: vértice:distância
    verticeDistante = None
    maiorDistancia = -1

    for vertice, distancia in distancia.items():
        if distancia < float('inf') and distancia > maiorDistancia: #ignora vértices inalcançáveis
            maiorDistancia = distancia
            verticeDistante = (vertice, distancia)

    return verticeDistante #retorna o vértice mais distante e sua distância

print(grauMaximo)
print(grauMinimo)

caminho10 = caminho10Arestas(digrafo)
print(f"c) caminho com ≥ 10 arestas: {caminho10}")

ciclo5 = ciclo5Arestas(digrafo)
print(f"d) ciclo com ≥ 5 arestas: {ciclo5}")

verticeDistante, distancia = verticeMaisDistante(digrafo, origem=129)
print(f"e) vertice mais distante de 129: {verticeDistante} com distancia {distancia}")

_, numeroDeCores = coloracaoDigrafo(digrafo)
print(f"f) quantidade de cores na coloração propria: {numeroDeCores}")