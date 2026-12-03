# 1. Image de base
FROM python:3.11-slim

# 2. Dossier de travail
WORKDIR /app

# 3. Copier les dépendances
COPY requirements.txt .

# 4. Installer les bibliothèques
RUN pip install --no-cache-dir --default-timeout=300 --retries 10 -r requirements.txt

# 5. Copier le code
COPY app.py .

# 6. Copier le modèle
COPY model/ model/

# 7. Variable d'environnement
ENV MODEL_URI=model

# 8. Port de l'API
EXPOSE 8000

# 9. Démarrer l'application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]