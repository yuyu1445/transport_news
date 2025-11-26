FROM python:3.12-slim

WORKDIR /app

# Copia il requirements dalla root del progetto
COPY ../requirements_frontend.txt requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

# Copia tutto il codice del frontend
COPY . /app/frontend

# Esponi la porta
EXPOSE 8501

CMD ["streamlit", "run", "frontend/my_app.py", "--server.address=0.0.0.0"]
