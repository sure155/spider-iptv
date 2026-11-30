FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy requirements first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install PyMySQL for MariaDB compatibility (replaces mysql-connector-python)
RUN pip install --no-cache-dir pymysql

# Copy application code
COPY . .

# Create data directory for volume mount
RUN mkdir -p /app/data

# Default environment variables (can be overridden)
ENV DB_HOST=127.0.0.1 \
    DB_PORT=3306 \
    DB_USER=iptv \
    DB_PASSWORD=iptv \
    DB_NAME=iptv \
    QUAKE_TOKEN="" \
    TZ=Asia/Shanghai

# Run the main scraper
CMD ["python", "main.py"]