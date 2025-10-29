"""
Script de demonstração visual dos resultados esperados do PySpark
Este script simula a saída do main.py sem precisar instalar o PySpark
"""


def print_separador(titulo: str):
    """Imprime um separador visual com título"""
    print("\n" + "=" * 80)
    print(f"  {titulo}")
    print("=" * 80 + "\n")


def main():
    """Demonstra a saída esperada do processamento PySpark"""

    print("\n")
    print("*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 20 + "PROCESSAMENTO DE VENDAS COM PYSPARK" + " " * 23 + "*")
    print("*" + " " * 25 + "(DEMO - SAÍDA SIMULADA)" + " " * 30 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80)

    # 1. Spark Session
    print_separador("1. INICIANDO SPARK SESSION")
    print("Spark Session criada com sucesso!")
    print("Versão do Spark: 3.5.0")

    # 2. Processamento
    print_separador("2. PROCESSANDO DADOS DE VENDAS")
    print("Executando pipeline completo de processamento...")

    # 3. DataFrame Original
    print_separador("3. DATAFRAME ORIGINAL DE VENDAS")
    print("Dados mocados de vendas (10 registros):")
    print("""
+--------+-----------+--------+-------------+--------------+----------+----------------+
|id_venda|data_venda |produto |categoria    |preco_unitario|quantidade|cidade          |
+--------+-----------+--------+-------------+--------------+----------+----------------+
|1       |2024-01-15 |Notebook|Eletrônicos  |3500.0        |2         |São Paulo       |
|2       |2024-01-16 |Mouse   |Eletrônicos  |80.0          |5         |Rio de Janeiro  |
|3       |2024-01-17 |Teclado |Eletrônicos  |250.0         |3         |São Paulo       |
|4       |2024-01-18 |Monitor |Eletrônicos  |1200.0        |1         |Belo Horizonte  |
|5       |2024-01-19 |Cadeira |Móveis       |800.0         |2         |São Paulo       |
|6       |2024-01-20 |Mesa    |Móveis       |1500.0        |1         |Rio de Janeiro  |
|7       |2024-01-21 |Webcam  |Eletrônicos  |350.0         |4         |Curitiba        |
|8       |2024-01-22 |Headset |Eletrônicos  |200.0         |3         |São Paulo       |
|9       |2024-01-23 |Luminária|Móveis      |120.0         |5         |Porto Alegre    |
|10      |2024-01-24 |Mousepad|Eletrônicos  |50.0          |10        |São Paulo       |
+--------+-----------+--------+-------------+--------------+----------+----------------+
""")

    # 4. DataFrame com valor total
    print_separador("4. VENDAS COM VALOR TOTAL CALCULADO")
    print("Adicionada coluna 'valor_total' (preco_unitario * quantidade):")
    print("""
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
|id_venda|data_venda |produto |categoria    |preco_unitario|quantidade|cidade          |valor_total|
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
|1       |2024-01-15 |Notebook|Eletrônicos  |3500.0        |2         |São Paulo       |7000.0     |
|2       |2024-01-16 |Mouse   |Eletrônicos  |80.0          |5         |Rio de Janeiro  |400.0      |
|3       |2024-01-17 |Teclado |Eletrônicos  |250.0         |3         |São Paulo       |750.0      |
|4       |2024-01-18 |Monitor |Eletrônicos  |1200.0        |1         |Belo Horizonte  |1200.0     |
|5       |2024-01-19 |Cadeira |Móveis       |800.0         |2         |São Paulo       |1600.0     |
|6       |2024-01-20 |Mesa    |Móveis       |1500.0        |1         |Rio de Janeiro  |1500.0     |
|7       |2024-01-21 |Webcam  |Eletrônicos  |350.0         |4         |Curitiba        |1400.0     |
|8       |2024-01-22 |Headset |Eletrônicos  |200.0         |3         |São Paulo       |600.0      |
|9       |2024-01-23 |Luminária|Móveis      |120.0         |5         |Porto Alegre    |600.0      |
|10      |2024-01-24 |Mousepad|Eletrônicos  |50.0          |10        |São Paulo       |500.0      |
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
""")

    # 5. Agregação por categoria
    print_separador("5. AGREGAÇÃO POR CATEGORIA")
    print("Total de vendas, média e quantidade por categoria:")
    print("""
+------------+------------+------------+-----------------+
|categoria   |total_vendas|media_vendas|quantidade_vendas|
+------------+------------+------------+-----------------+
|Eletrônicos |11850.0     |1693.57     |7                |
|Móveis      |3700.0      |1233.33     |3                |
+------------+------------+------------+-----------------+
""")

    # 6. Agregação por cidade
    print_separador("6. AGREGAÇÃO POR CIDADE")
    print("Total de vendas e quantidade por cidade:")
    print("""
+----------------+------------+-----------------+
|cidade          |total_vendas|quantidade_vendas|
+----------------+------------+-----------------+
|São Paulo       |10450.0     |5                |
|Rio de Janeiro  |1900.0      |2                |
|Belo Horizonte  |1200.0      |1                |
|Curitiba        |1400.0      |1                |
|Porto Alegre    |600.0       |1                |
+----------------+------------+-----------------+
""")

    # 7. Vendas acima de 500
    print_separador("7. VENDAS COM VALOR ACIMA DE R$ 500,00")
    print("Filtro aplicado: valor_total > 500")
    print("""
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
|id_venda|data_venda |produto |categoria    |preco_unitario|quantidade|cidade          |valor_total|
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
|1       |2024-01-15 |Notebook|Eletrônicos  |3500.0        |2         |São Paulo       |7000.0     |
|3       |2024-01-17 |Teclado |Eletrônicos  |250.0         |3         |São Paulo       |750.0      |
|4       |2024-01-18 |Monitor |Eletrônicos  |1200.0        |1         |Belo Horizonte  |1200.0     |
|5       |2024-01-19 |Cadeira |Móveis       |800.0         |2         |São Paulo       |1600.0     |
|6       |2024-01-20 |Mesa    |Móveis       |1500.0        |1         |Rio de Janeiro  |1500.0     |
|7       |2024-01-21 |Webcam  |Eletrônicos  |350.0         |4         |Curitiba        |1400.0     |
|8       |2024-01-22 |Headset |Eletrônicos  |200.0         |3         |São Paulo       |600.0      |
|9       |2024-01-23 |Luminária|Móveis      |120.0         |5         |Porto Alegre    |600.0      |
+--------+-----------+--------+-------------+--------------+----------+----------------+-----------+
""")

    # 8. Estatísticas
    print_separador("8. ESTATÍSTICAS GERAIS")
    print("Total de vendas processadas: 10")
    print("Valor total de todas as vendas: R$ 15,550.00")
    print("Ticket médio: R$ 1,555.00")
    print("\nCategoria com maior faturamento: Eletrônicos")
    print("Total da categoria: R$ 11,850.00")
    print("\nCidade com maior faturamento: São Paulo")
    print("Total da cidade: R$ 10,450.00")

    # 9. Finalização
    print_separador("9. FINALIZAÇÃO")
    print("Processamento concluído com sucesso!")
    print("Encerrando Spark Session...")
    print("Spark Session encerrada.")

    print("\n" + "*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 27 + "FIM DA EXECUÇÃO" + " " * 36 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80 + "\n")

    print("\n" + "=" * 80)
    print("NOTA: Esta é uma demonstração visual da saída esperada.")
    print("Para executar com PySpark real, use Docker:")
    print("  docker-compose up --build")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    main()
