"""
Módulo para processamento de dados de vendas usando PySpark
"""
from pyspark.sql import SparkSession, DataFrame
from pyspark.sql.functions import col, sum as spark_sum, avg, count, round as spark_round


def criar_spark_session(app_name: str = "VendasApp") -> SparkSession:
    """
    Cria uma sessão Spark local para testes

    Args:
        app_name: Nome da aplicação Spark

    Returns:
        SparkSession configurada
    """
    spark = SparkSession.builder \
        .appName(app_name) \
        .master("local[*]") \
        .config("spark.sql.shuffle.partitions", "2") \
        .getOrCreate()

    spark.sparkContext.setLogLevel("ERROR")
    return spark


def criar_dataframe_vendas_mock(spark: SparkSession) -> DataFrame:
    """
    Cria um DataFrame mocado com dados de vendas

    Args:
        spark: SparkSession ativa

    Returns:
        DataFrame com dados de vendas mocados
    """
    dados_vendas = [
        (1, "2024-01-15", "Notebook", "Eletrônicos", 3500.00, 2, "São Paulo"),
        (2, "2024-01-16", "Mouse", "Eletrônicos", 80.00, 5, "Rio de Janeiro"),
        (3, "2024-01-17", "Teclado", "Eletrônicos", 250.00, 3, "São Paulo"),
        (4, "2024-01-18", "Monitor", "Eletrônicos", 1200.00, 1, "Belo Horizonte"),
        (5, "2024-01-19", "Cadeira", "Móveis", 800.00, 2, "São Paulo"),
        (6, "2024-01-20", "Mesa", "Móveis", 1500.00, 1, "Rio de Janeiro"),
        (7, "2024-01-21", "Webcam", "Eletrônicos", 350.00, 4, "Curitiba"),
        (8, "2024-01-22", "Headset", "Eletrônicos", 200.00, 3, "São Paulo"),
        (9, "2024-01-23", "Luminária", "Móveis", 120.00, 5, "Porto Alegre"),
        (10, "2024-01-24", "Mousepad", "Eletrônicos", 50.00, 10, "São Paulo"),
    ]

    colunas = ["id_venda", "data_venda", "produto", "categoria",
               "preco_unitario", "quantidade", "cidade"]

    df = spark.createDataFrame(dados_vendas, colunas)
    return df


def calcular_valor_total(df: DataFrame) -> DataFrame:
    """
    Adiciona coluna com o valor total da venda (preço * quantidade)

    Args:
        df: DataFrame de vendas

    Returns:
        DataFrame com coluna valor_total adicionada
    """
    return df.withColumn("valor_total",
                        spark_round(col("preco_unitario") * col("quantidade"), 2))


def agregar_por_categoria(df: DataFrame) -> DataFrame:
    """
    Agrega vendas por categoria calculando totais e médias

    Args:
        df: DataFrame de vendas com valor_total

    Returns:
        DataFrame agregado por categoria
    """
    return df.groupBy("categoria") \
        .agg(
            spark_sum("valor_total").alias("total_vendas"),
            spark_round(avg("valor_total"), 2).alias("media_vendas"),
            count("id_venda").alias("quantidade_vendas")
        ) \
        .orderBy(col("total_vendas").desc())


def agregar_por_cidade(df: DataFrame) -> DataFrame:
    """
    Agrega vendas por cidade

    Args:
        df: DataFrame de vendas com valor_total

    Returns:
        DataFrame agregado por cidade
    """
    return df.groupBy("cidade") \
        .agg(
            spark_sum("valor_total").alias("total_vendas"),
            count("id_venda").alias("quantidade_vendas")
        ) \
        .orderBy(col("total_vendas").desc())


def filtrar_vendas_acima_valor(df: DataFrame, valor_minimo: float) -> DataFrame:
    """
    Filtra vendas com valor total acima de um mínimo

    Args:
        df: DataFrame de vendas com valor_total
        valor_minimo: Valor mínimo para filtrar

    Returns:
        DataFrame filtrado
    """
    return df.filter(col("valor_total") > valor_minimo)


def processar_vendas_completo(spark: SparkSession) -> dict:
    """
    Executa o pipeline completo de processamento de vendas

    Args:
        spark: SparkSession ativa

    Returns:
        Dicionário com os DataFrames processados
    """
    # Criar DataFrame mocado
    df_vendas = criar_dataframe_vendas_mock(spark)

    # Calcular valor total
    df_com_total = calcular_valor_total(df_vendas)

    # Agregar por categoria
    df_por_categoria = agregar_por_categoria(df_com_total)

    # Agregar por cidade
    df_por_cidade = agregar_por_cidade(df_com_total)

    # Filtrar vendas acima de 500
    df_vendas_altas = filtrar_vendas_acima_valor(df_com_total, 500.0)

    return {
        "vendas_original": df_vendas,
        "vendas_com_total": df_com_total,
        "por_categoria": df_por_categoria,
        "por_cidade": df_por_cidade,
        "vendas_altas": df_vendas_altas
    }
