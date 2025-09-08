class Vertice:
    def __init__(self, rotulo: str):
        self.rotulo = rotulo
        self.visitando = False
        self.adjacentes = []

    def adiciona_adjacente(self, adjacente):
        self.adjacentes.append(adjacente)

    def mostra_adjacentes(self):
        return [(adj.vertice.rotulo, adj.custo) for adj in self.adjacentes]


class Adjacente:
    def __init__(self, vertice, custo: int):
        self.vertice = vertice
        self.custo = custo


class Grafo:
    def __init__(self):
        self.vertices = self._criar_vertices()
        self._criar_adjacencias()

    def _criar_vertices(self):
        return {
            "Arad": Vertice("Arad"),
            "Zerind": Vertice("Zerind"),
            "Oradea": Vertice("Oradea"),
            "Sibiu": Vertice("Sibiu"),
            "Timisoara": Vertice("Timisoara"),
            "Lugoj": Vertice("Lugoj"),
            "Mehadia": Vertice("Mehadia"),
            "Dobreta": Vertice("Dobreta"),
            "Craiova": Vertice("Craiova"),
            "Rimnicu": Vertice("Rimnicu"),
            "Fagaras": Vertice("Fagaras"),
            "Pitesti": Vertice("Pitesti"),
            "Bucharest": Vertice("Bucharest"),
            "Giurgiu": Vertice("Giurgiu"),
        }

    def _criar_adjacencias(self):
        v = self.vertices

        v["Arad"].adiciona_adjacente(Adjacente(v["Zerind"], 75))
        v["Arad"].adiciona_adjacente(Adjacente(v["Sibiu"], 140))
        v["Arad"].adiciona_adjacente(Adjacente(v["Timisoara"], 118))

        v["Zerind"].adiciona_adjacente(Adjacente(v["Oradea"], 71))
        v["Oradea"].adiciona_adjacente(Adjacente(v["Sibiu"], 151))

        v["Sibiu"].adiciona_adjacente(Adjacente(v["Fagaras"], 99))
        v["Sibiu"].adiciona_adjacente(Adjacente(v["Rimnicu"], 80))

        v["Timisoara"].adiciona_adjacente(Adjacente(v["Lugoj"], 111))
        v["Lugoj"].adiciona_adjacente(Adjacente(v["Mehadia"], 70))
        v["Mehadia"].adiciona_adjacente(Adjacente(v["Dobreta"], 75))
        v["Dobreta"].adiciona_adjacente(Adjacente(v["Craiova"], 120))

        v["Craiova"].adiciona_adjacente(Adjacente(v["Pitesti"], 138))
        v["Craiova"].adiciona_adjacente(Adjacente(v["Rimnicu"], 146))

        v["Rimnicu"].adiciona_adjacente(Adjacente(v["Pitesti"], 97))

        v["Fagaras"].adiciona_adjacente(Adjacente(v["Bucharest"], 211))
        v["Pitesti"].adiciona_adjacente(Adjacente(v["Bucharest"], 101))
        v["Bucharest"].adiciona_adjacente(Adjacente(v["Giurgiu"], 90))

    def obter_adjacentes(self, cidade: str):
        if cidade in self.vertices:
            return self.vertices[cidade].mostra_adjacentes()
        return []
