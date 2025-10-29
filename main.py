"""
Script principal para demonstração do processamento de vendas com PySpark

Este script demonstra:
- Criação de DataFrames mocados
- Transformações e agregações
- Visualização dos resultados com show()
"""
from src.vendas_processor import (
    criar_spark_session,
    processar_vendas_completo
)


def imprimir_separador(titulo: str):
    """Imprime um separador visual com título"""
    print("\n" + "=" * 80)
    print(f"  {titulo}")
    print("=" * 80 + "\n")


def main():
    """Função principal que executa o pipeline de processamento"""

    print("\n")
    print("*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 20 + "PROCESSAMENTO DE VENDAS COM PYSPARK" + " " * 23 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80)

    # Criar SparkSession
    imprimir_separador("1. INICIANDO SPARK SESSION")
    spark = criar_spark_session("DemoVendas")
    print("Spark Session criada com sucesso!")
    print(f"Versão do Spark: {spark.version}")

    # Processar vendas
    imprimir_separador("2. PROCESSANDO DADOS DE VENDAS")
    print("Executando pipeline completo de processamento...")
    resultados = processar_vendas_completo(spark)

    # Mostrar DataFrame original
    imprimir_separador("3. DATAFRAME ORIGINAL DE VENDAS")
    print("Dados mocados de vendas (10 registros):")
    resultados["vendas_original"].show(truncate=False)

    # Mostrar DataFrame com valor total
    imprimir_separador("4. VENDAS COM VALOR TOTAL CALCULADO")
    print("Adicionada coluna 'valor_total' (preco_unitario * quantidade):")
    resultados["vendas_com_total"].show(truncate=False)

    # Mostrar agregação por categoria
    imprimir_separador("5. AGREGAÇÃO POR CATEGORIA")
    print("Total de vendas, média e quantidade por categoria:")
    resultados["por_categoria"].show(truncate=False)

    # Mostrar agregação por cidade
    imprimir_separador("6. AGREGAÇÃO POR CIDADE")
    print("Total de vendas e quantidade por cidade:")
    resultados["por_cidade"].show(truncate=False)

    # Mostrar vendas acima de 500
    imprimir_separador("7. VENDAS COM VALOR ACIMA DE R$ 500,00")
    print("Filtro aplicado: valor_total > 500")
    resultados["vendas_altas"].show(truncate=False)

    # Estatísticas adicionais
    imprimir_separador("8. ESTATÍSTICAS GERAIS")

    total_vendas = resultados["vendas_com_total"].count()
    print(f"Total de vendas processadas: {total_vendas}")

    # Soma total de todas as vendas
    from pyspark.sql.functions import sum as spark_sum
    valor_total_geral = resultados["vendas_com_total"].agg(
        spark_sum("valor_total").alias("total")
    ).collect()[0][0]
    print(f"Valor total de todas as vendas: R$ {valor_total_geral:,.2f}")

    # Ticket médio
    ticket_medio = valor_total_geral / total_vendas
    print(f"Ticket médio: R$ {ticket_medio:,.2f}")

    # Categoria mais vendida
    categoria_top = resultados["por_categoria"].first()
    print(f"\nCategoria com maior faturamento: {categoria_top['categoria']}")
    print(f"Total da categoria: R$ {categoria_top['total_vendas']:,.2f}")

    # Cidade mais vendida
    cidade_top = resultados["por_cidade"].first()
    print(f"\nCidade com maior faturamento: {cidade_top['cidade']}")
    print(f"Total da cidade: R$ {cidade_top['total_vendas']:,.2f}")

    # Finalizar
    imprimir_separador("9. FINALIZAÇÃO")
    print("Processamento concluído com sucesso!")
    print("Encerrando Spark Session...")
    spark.stop()
    print("Spark Session encerrada.")

    print("\n" + "*" * 80)
    print("*" + " " * 78 + "*")
    print("*" + " " * 27 + "FIM DA EXECUÇÃO" + " " * 36 + "*")
    print("*" + " " * 78 + "*")
    print("*" * 80 + "\n")


if __name__ == "__main__":
    main()
