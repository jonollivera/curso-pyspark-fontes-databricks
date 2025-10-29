# Dockerfile para executar o projeto PySpark

FROM python:3.11-slim

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    openjdk-17-jre-headless \
    && rm -rf /var/lib/apt/lists/*

# Configurar variáveis de ambiente Java
ENV JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64

# Criar diretório de trabalho
WORKDIR /app

# Copiar arquivos do projeto
COPY requirements.txt .
COPY src/ src/
COPY tests/ tests/
COPY main.py .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Comando padrão
CMD ["python", "main.py"]
