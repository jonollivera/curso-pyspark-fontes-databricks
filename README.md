# Projeto PySpark - Processamento de Vendas

Projeto de demonstração de processamento de dados com PySpark usando DataFrames mocados.

## Estrutura do Projeto

```
.
├── src/
│   ├── __init__.py
│   └── vendas_processor.py        # Módulo com funções de processamento
├── tests/
│   ├── __init__.py
│   └── test_vendas_processor.py   # Testes unitários
├── main.py                        # Script principal de execução (requer PySpark)
├── demo_output.py                 # Demonstração visual da saída esperada
├── Dockerfile                     # Configuração Docker
├── docker-compose.yml             # Orquestração Docker
├── requirements.txt               # Dependências do projeto
└── README.md                      # Este arquivo
```

## Funcionalidades

O projeto demonstra:

- Criação de DataFrames mocados com dados de vendas
- Cálculo de valor total (preço unitário × quantidade)
- Agregações por categoria e cidade
- Filtragem de dados
- Testes unitários com DataFrames mocados

## Instalação

1. Certifique-se de ter Python 3.8+ instalado
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como Executar

### Opção 1: Demonstração Visual (sem instalar PySpark)

A forma mais rápida de ver os resultados esperados:

```bash
python3 demo_output.py
```

Este script mostra a saída formatada que o PySpark geraria, sem precisar instalar nenhuma dependência.

### Opção 2: Executar com Docker (Recomendado)

A forma mais fácil de executar o código PySpark real:

```bash
# Construir e executar o container
docker-compose up --build

# Ou usando Docker diretamente
docker build -t pyspark-vendas .
docker run pyspark-vendas
```

### Opção 3: Executar localmente (requer Java + PySpark)

1. Instale Java 11 ou superior
2. Instale as dependências Python:

```bash
pip install -r requirements.txt
```

3. Execute o script principal:

```bash
python main.py
```

### Executar os testes

Com Docker:

```bash
docker-compose run pyspark-app python -m unittest discover tests/ -v
```

Localmente:

```bash
python -m unittest discover tests/ -v
```

## Exemplo de Saída

O script main.py produz uma saída formatada mostrando:

1. Inicialização da Spark Session
2. DataFrame original com 10 registros de vendas
3. Cálculos de valor total
4. Agregações e estatísticas
5. Análises por categoria e cidade

## Estrutura dos Dados

O DataFrame mocado contém:

- `id_venda`: Identificador da venda
- `data_venda`: Data da transação
- `produto`: Nome do produto
- `categoria`: Categoria do produto
- `preco_unitario`: Preço unitário
- `quantidade`: Quantidade vendida
- `cidade`: Cidade da venda
- `valor_total`: Calculado (preço × quantidade)

## Tecnologias

- PySpark 3.4+
- Python 3.8+
- Unittest (testes)
