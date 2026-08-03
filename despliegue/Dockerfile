# Imagen base oficial de Python
FROM python:3.11-slim

# Evita crear archivos .pyc
ENV PYTHONDONTWRITEBYTECODE=1

# Muestra los logs inmediatamente
ENV PYTHONUNBUFFERED=1

# Directorio de trabajo
WORKDIR /app

# Copiar primero los requirements
COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir --upgrade pip

RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del proyecto
COPY . .

# Puerto por defecto
EXPOSE 8000

# Ejecutar la aplicación
CMD ["python", "main.py"]