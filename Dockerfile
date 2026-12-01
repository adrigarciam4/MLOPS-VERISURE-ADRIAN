# Imagen de la API (actividad, parte opcional). Entrena antes de construir.
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt fastapi uvicorn
COPY src/ src/
COPY api/ api/
COPY artefactos/ artefactos/
EXPOSE 8000
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
