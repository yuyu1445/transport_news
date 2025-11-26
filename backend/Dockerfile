FROM python:3.12-slim

WORKDIR /app
COPY ./ app

# Copia il requirements dalla root del progetto
COPY ../backend_requirement.txt requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

# Copia tutto il codice del backend
COPY . /app/backend




# Esponi la porta
EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]