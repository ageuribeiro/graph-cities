# 🌍 Graph Cities - Romania Map Example

## 📌 Descrição
Este projeto implementa um **grafo de cidades da Romênia**, simulando conexões entre cidades e custos de deslocamento.  
Pode ser usado como base para estudos de **algoritmos de busca, grafos e otimização de rotas**.

## 🛠️ Tecnologias
- Python 3.10+
- Pytest (para testes unitários)

## 📂 Estrutura
```bash
/graph-cities
|----scripts/
| |---graph.py #Definição das classes
| |---main.py #Execução
|----tests/
| |---test_graph.py #Testes unitários
|---README.md
```

## 🚀 Como Executar
1. Clone o repositório
```bash
git clone https://github.com/seuusuario/graph-cities.git
cd graph-cities
```

2. Crie ambiente virtual e instale as dependencias
```bash
python -m venv venv
source venv/bin/activate # Linux/Mac
venv/Scripts/activate # Windows
pip install -r requirements.txt
```

3. Rode a aplicação
```bash
python scripts/main.py
```

4. Rode os testes
```bash
pytest
```

# 📊 Exemplos de Saída

```less
Cidades adjacentes a Arad:
- Zerind (custo: 75)
- Sibiu (custo: 140)
- Timisoara (custo: 118)
```