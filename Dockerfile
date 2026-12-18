
# Étape 1 : Build
FROM python:3.15-slim AS build

WORKDIR /app

# Installer les dépendances Python dans /install
COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# Étape 2 : Image finale
FROM python:3.15-slim

WORKDIR /app

# Mettre à jour les paquets système Debian
RUN apt-get update \
    && apt-get upgrade -y \
    && rm -rf /var/lib/apt/lists/*

# Copier uniquement les dépendances installées
COPY --from=build /install /usr/local

# Copier le code de l'application
COPY . .

# Argument de build et variable d'environnement
ARG APP_VERSION=1.0.0
ENV APP_VERSION=${APP_VERSION}

# Base de données SQLite
ENV VINCITASKS_DB=/tmp/vincitasks.db

# Créer un utilisateur non-root (UID 10001)
RUN useradd --uid 10001 --create-home appuser

USER 10001

# Port utilisé par Gunicorn
EXPOSE 8000

# Vérifier que l'application répond
HEALTHCHECK --interval=30s --timeout=5s \
    --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)" || exit 1

# Démarrer l'application
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
