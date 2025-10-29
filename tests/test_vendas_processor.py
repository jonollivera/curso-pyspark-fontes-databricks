"""
Testes unitários para o módulo vendas_processor
"""
import unittest
from pyspark.sql import SparkSession
from src.vendas_processor import (
    criar_spark_session,
    criar_dataframe_vendas_mock,
    calcular_valor_total,
    agregar_por_categoria,
    agregar_por_cidade,
    filtrar_vendas_acima_valor
)


class TestVendasProcessor(unittest.TestCase):
    """Testes para processamento de vendas com PySpark"""

    @classmethod
    def setUpClass(cls):
        """Configura a SparkSession para todos os testes"""
        cls.spark = criar_spark_session("TestVendas")

    @classmethod
    def tearDownClass(cls):
        """Encerra a SparkSession após os testes"""
        cls.spark.stop()

    def test_criar_dataframe_vendas_mock(self):
        """Testa criação do DataFrame mocado"""
        df = criar_dataframe_vendas_mock(self.spark)

        # Verifica se o DataFrame foi criado
        self.assertIsNotNone(df)

        # Verifica a quantidade de registros
        count = df.count()
        self.assertEqual(count, 10)

        # Verifica as colunas esperadas
        colunas_esperadas = ["id_venda", "data_venda", "produto", "categoria",
                            "preco_unitario", "quantidade", "cidade"]
        self.assertEqual(df.columns, colunas_esperadas)

    def test_calcular_valor_total(self):
        """Testa cálculo do valor total"""
        df = criar_dataframe_vendas_mock(self.spark)
        df_com_total = calcular_valor_total(df)

        # Verifica se a coluna foi adicionada
        self.assertIn("valor_total", df_com_total.columns)

        # Verifica um cálculo específico (Notebook: 3500 * 2 = 7000)
        valor_notebook = df_com_total.filter(
            df_com_total.produto == "Notebook"
        ).select("valor_total").collect()[0][0]

        self.assertEqual(valor_notebook, 7000.0)

    def test_agregar_por_categoria(self):
        """Testa agregação por categoria"""
        df = criar_dataframe_vendas_mock(self.spark)
        df_com_total = calcular_valor_total(df)
        df_agregado = agregar_por_categoria(df_com_total)

        # Verifica se tem registros
        count = df_agregado.count()
        self.assertGreater(count, 0)

        # Verifica as colunas do resultado
        colunas_esperadas = ["categoria", "total_vendas", "media_vendas", "quantidade_vendas"]
        self.assertEqual(df_agregado.columns, colunas_esperadas)

        # Verifica se está ordenado por total_vendas (decrescente)
        resultado = df_agregado.collect()
        self.assertGreaterEqual(resultado[0][1], resultado[-1][1])

    def test_agregar_por_cidade(self):
        """Testa agregação por cidade"""
        df = criar_dataframe_vendas_mock(self.spark)
        df_com_total = calcular_valor_total(df)
        df_agregado = agregar_por_cidade(df_com_total)

        # Verifica se tem registros
        count = df_agregado.count()
        self.assertGreater(count, 0)

        # Verifica as colunas do resultado
        colunas_esperadas = ["cidade", "total_vendas", "quantidade_vendas"]
        self.assertEqual(df_agregado.columns, colunas_esperadas)

    def test_filtrar_vendas_acima_valor(self):
        """Testa filtro de vendas acima de um valor"""
        df = criar_dataframe_vendas_mock(self.spark)
        df_com_total = calcular_valor_total(df)
        df_filtrado = filtrar_vendas_acima_valor(df_com_total, 500.0)

        # Verifica se tem registros
        count = df_filtrado.count()
        self.assertGreater(count, 0)

        # Verifica se todos os valores são maiores que 500
        valores = [row.valor_total for row in df_filtrado.collect()]
        for valor in valores:
            self.assertGreater(valor, 500.0)

    def test_dataframe_mock_com_dados_especificos(self):
        """Testa DataFrame mocado com dados específicos para validação"""
        # Cria DataFrame mock personalizado
        dados_teste = [
            (1, "2024-01-01", "Produto A", "Categoria A", 100.0, 2, "Cidade A"),
            (2, "2024-01-02", "Produto B", "Categoria B", 200.0, 3, "Cidade B"),
        ]

        colunas = ["id_venda", "data_venda", "produto", "categoria",
                  "preco_unitario", "quantidade", "cidade"]

        df_mock = self.spark.createDataFrame(dados_teste, colunas)

        # Testa transformação
        df_com_total = calcular_valor_total(df_mock)

        # Valida os cálculos
        resultados = df_com_total.select("produto", "valor_total").collect()

        self.assertEqual(resultados[0].valor_total, 200.0)  # 100 * 2
        self.assertEqual(resultados[1].valor_total, 600.0)  # 200 * 3


if __name__ == "__main__":
    unittest.main()
