#!/bin/bash

# Script de execução do projeto PySpark - Processamento de Vendas

echo "====================================================================="
echo "  PROJETO PYSPARK - PROCESSAMENTO DE VENDAS"
echo "====================================================================="
echo ""
echo "Escolha uma opção:"
echo ""
echo "  1. Demo Visual (sem PySpark instalado)"
echo "  2. Executar com Docker"
echo "  3. Executar localmente (requer PySpark + Java)"
echo "  4. Executar testes com Docker"
echo "  5. Executar testes localmente"
echo ""
read -p "Opção: " opcao

case $opcao in
    1)
        echo ""
        echo "Executando demonstração visual..."
        echo ""
        python3 demo_output.py
        ;;
    2)
        echo ""
        echo "Executando com Docker..."
        echo ""
        docker-compose up --build
        ;;
    3)
        echo ""
        echo "Executando localmente..."
        echo ""
        python3 main.py
        ;;
    4)
        echo ""
        echo "Executando testes com Docker..."
        echo ""
        docker-compose run pyspark-app python -m unittest discover tests/ -v
        ;;
    5)
        echo ""
        echo "Executando testes localmente..."
        echo ""
        python3 -m unittest discover tests/ -v
        ;;
    *)
        echo "Opção inválida!"
        exit 1
        ;;
esac
