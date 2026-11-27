FROM python:3.9-slim

WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY src/ src/
COPY config/ config/

# Variáveis de ambiente padrão
ENV PYTHONUNBUFFERED=1
ENV LOG_LEVEL=INFO

# Executar aplicação
CMD ["python", "-m", "src.main"]
