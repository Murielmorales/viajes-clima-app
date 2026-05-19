#!/bin/bash

# 1. Generación dinámica del Dockerfile (Requerimiento de la guía)
cat << 'DOCKER' > Dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
DOCKER

echo "-> Dockerfile generado dinámicamente con éxito."

# 2. Construir la imagen de Docker
echo "-> Construyendo la imagen 'docker-viajes'..."
docker build -t docker-viajes .

# 3. Ejecutar el contenedor pasando la variable de entorno y asignando el nombre obligatorio
echo "-> Ejecutando contenedor 'samplerunning'..."
docker run --name samplerunning -e API_KEY_VIAJES=$API_KEY_VIAJES docker-viajes
