import pytest
import sys,os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from scripts.graph import Grafo



def test_adjacentes_arad():
    grafo = Grafo()
    adjacentes = grafo.obter_adjacentes("Arad")
    cidades = [cidade for cidade, _ in adjacentes]

    assert "Zerind" in cidades
    assert "Sibiu" in cidades
    assert "Timisoara" in cidades
