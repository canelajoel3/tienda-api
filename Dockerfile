# Usa una imagen oficial de Python como base
FROM python:3.11-slim

# Define el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de requerimientos primero
COPY requirements.txt .

# Instala las dependencias de tu proyecto
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el contenido de tu carpeta Fast_API al contenedor
COPY . .

# Expone el puerto en el que corre FastAPI
EXPOSE 8000

# Comando para arrancar tu aplicación con Uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
