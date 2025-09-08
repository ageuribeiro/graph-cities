from graph import Grafo

def main():
    grafo = Grafo()
    cidade = "Arad"
    adjacentes = grafo.obter_adjacentes(cidade)

    print(f"Cidades adjacentes a {cidade}:")
    for adj in adjacentes:
        print(f"- {adj[0]} (custo: {adj[1]})")

if __name__ == "__main__":
    main()
