# 🧪 Document 5 — Cas Pratiques : 25 Exercices Progressifs Docker + Compose

> Avec corrections détaillées — Du débutant à l'avancé

---

## 🟢 Niveau 1 — Découverte (Exercices 1-5)

---

### Exercice 1 — Mon premier conteneur

**Objectif** : Lancer un conteneur Nginx et accéder à sa page par défaut.

**Énoncé** :
1. Lancer un conteneur Nginx en arrière-plan, accessible sur le port 8080
2. Vérifier qu'il fonctionne avec `curl`
3. Stopper et supprimer le conteneur

<details>
<summary>💡 Correction</summary>

```bash
# Lancer
docker run -d --name web -p 8080:80 nginx:alpine

# Vérifier
curl http://localhost:8080
# → Page HTML de bienvenue Nginx

# Stopper et supprimer
docker stop web
docker rm web

# Ou en une commande
docker rm -f web
```
</details>

---

### Exercice 2 — Explorer un conteneur

**Objectif** : Entrer dans un conteneur et explorer son système de fichiers.

**Énoncé** :
1. Lancer un conteneur Ubuntu en mode interactif
2. Installer `curl` dedans
3. Vérifier la version de l'OS
4. Quitter

<details>
<summary>💡 Correction</summary>

```bash
# Lancer en interactif
docker run -it --name explore ubuntu:22.04 bash

# Dans le conteneur :
apt-get update && apt-get install -y curl
cat /etc/os-release
curl --version
exit

# Nettoyer
docker rm explore
```
</details>

---

### Exercice 3 — Mon premier Dockerfile

**Objectif** : Créer une image Docker pour un script Python simple.

**Énoncé** : Créer un fichier `hello.py` qui affiche "Bonjour Docker !" et un Dockerfile pour l'exécuter.

<details>
<summary>💡 Correction</summary>

```python
# hello.py
print("Bonjour Docker ! 🐳")
```

```dockerfile
# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY hello.py .
CMD ["python", "hello.py"]
```

```bash
docker build -t hello-docker .
docker run --rm hello-docker
# → Bonjour Docker ! 🐳
```
</details>

---

### Exercice 4 — Variables d'environnement

**Objectif** : Passer des variables d'environnement à un conteneur.

**Énoncé** : Créer un script Python qui lit une variable `NOM` et affiche "Bonjour {NOM} !". Lancer le conteneur avec différentes valeurs.

<details>
<summary>💡 Correction</summary>

```python
# greet.py
import os
nom = os.getenv("NOM", "Inconnu")
print(f"Bonjour {nom} ! 🎉")
```

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY greet.py .
ENV NOM=Docker
CMD ["python", "greet.py"]
```

```bash
docker build -t greeter .

# Valeur par défaut
docker run --rm greeter
# → Bonjour Docker ! 🎉

# Valeur personnalisée
docker run --rm -e NOM=Alice greeter
# → Bonjour Alice ! 🎉
```
</details>

---

### Exercice 5 — Exposer un port

**Objectif** : Créer un serveur HTTP Python et l'exposer.

**Énoncé** : Utiliser le serveur HTTP intégré de Python pour servir des fichiers sur le port 8000.

<details>
<summary>💡 Correction</summary>

```html
<!-- index.html -->
<!DOCTYPE html>
<html><body><h1>Mon serveur Docker 🐳</h1></body></html>
```

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY index.html .
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000"]
```

```bash
docker build -t mon-serveur .
docker run -d --name srv -p 8000:8000 mon-serveur
curl http://localhost:8000
# → <h1>Mon serveur Docker 🐳</h1>
docker rm -f srv
```
</details>

---

## 🟡 Niveau 2 — Volumes et Réseaux (Exercices 6-10)

---

### Exercice 6 — Bind mount (développement)

**Objectif** : Monter un dossier local pour voir les changements en temps réel.

**Énoncé** :
1. Créer un fichier `index.html` local
2. Le monter dans un conteneur Nginx
3. Modifier le fichier localement et voir le changement dans le navigateur

<details>
<summary>💡 Correction</summary>

```bash
# Créer le fichier
echo "<h1>Version 1</h1>" > index.html

# Lancer avec bind mount
docker run -d --name dev-web -p 8080:80 -v $(pwd)/index.html:/usr/share/nginx/html/index.html nginx:alpine

# Vérifier
curl http://localhost:8080
# → <h1>Version 1</h1>

# Modifier le fichier localement
echo "<h1>Version 2 - live reload!</h1>" > index.html

# Vérifier (sans relancer le conteneur !)
curl http://localhost:8080
# → <h1>Version 2 - live reload!</h1>

docker rm -f dev-web
```
</details>

---

### Exercice 7 — Volume nommé avec PostgreSQL

**Objectif** : Vérifier que les données persistent avec un volume nommé.

**Énoncé** :
1. Lancer PostgreSQL avec un volume nommé
2. Créer une table et insérer des données
3. Supprimer le conteneur
4. Relancer avec le même volume
5. Vérifier que les données sont toujours là

<details>
<summary>💡 Correction</summary>

```bash
# 1. Lancer PostgreSQL
docker run -d --name pg -e POSTGRES_PASSWORD=test -v pgtest:/var/lib/postgresql/data -p 5432:5432 postgres:16-alpine

# 2. Créer des données
docker exec -it pg psql -U postgres -c "CREATE TABLE users (id serial, name text);"
docker exec -it pg psql -U postgres -c "INSERT INTO users (name) VALUES ('Alice'), ('Bob');"
docker exec -it pg psql -U postgres -c "SELECT * FROM users;"
# → Alice, Bob

# 3. Supprimer le conteneur
docker rm -f pg

# 4. Relancer avec le même volume
docker run -d --name pg -e POSTGRES_PASSWORD=test -v pgtest:/var/lib/postgresql/data -p 5432:5432 postgres:16-alpine

# 5. Vérifier
docker exec -it pg psql -U postgres -c "SELECT * FROM users;"
# → Alice, Bob ✅ Les données persistent !

# Nettoyage
docker rm -f pg
docker volume rm pgtest
```
</details>

---

### Exercice 8 — Communication entre conteneurs

**Objectif** : Faire communiquer deux conteneurs via un réseau personnalisé.

**Énoncé** :
1. Créer un réseau `mon_net`
2. Lancer un conteneur Nginx nommé `web` sur ce réseau
3. Depuis un conteneur `curl`, accéder à `web` par son nom

<details>
<summary>💡 Correction</summary>

```bash
# 1. Créer le réseau
docker network create mon_net

# 2. Lancer Nginx
docker run -d --name web --network mon_net nginx:alpine

# 3. Tester la résolution DNS depuis un autre conteneur
docker run --rm --network mon_net curlimages/curl curl http://web
# → Page HTML Nginx ✅

# Nettoyage
docker rm -f web
docker network rm mon_net
```
</details>

---

### Exercice 9 — Isolation réseau

**Objectif** : Comprendre l'isolation réseau entre différents réseaux Docker.

**Énoncé** :
1. Créer deux réseaux : `net_a` et `net_b`
2. Lancer `service_a` sur `net_a` et `service_b` sur `net_b`
3. Vérifier que `service_a` ne peut PAS joindre `service_b`
4. Connecter `service_b` aussi à `net_a` et revérifier

<details>
<summary>💡 Correction</summary>

```bash
docker network create net_a
docker network create net_b

docker run -d --name service_a --network net_a nginx:alpine
docker run -d --name service_b --network net_b nginx:alpine

# Test : service_a ne peut pas joindre service_b
docker run --rm --network net_a curlimages/curl curl --max-time 3 http://service_b
# → Erreur : résolution DNS échoue ❌

# Connecter service_b à net_a aussi
docker network connect net_a service_b

# Re-test : maintenant ça marche
docker run --rm --network net_a curlimages/curl curl http://service_b
# → Page Nginx ✅

# Nettoyage
docker rm -f service_a service_b
docker network rm net_a net_b
```
</details>

---

### Exercice 10 — Volume en lecture seule

**Objectif** : Monter un fichier de configuration en lecture seule.

**Énoncé** : Lancer Nginx avec un fichier de configuration personnalisé monté en lecture seule (`:ro`).

<details>
<summary>💡 Correction</summary>

```bash
# Créer une config personnalisée
cat > custom.conf << 'EOF'
server {
    listen 80;
    location / {
        return 200 "Config personnalisee en lecture seule!\n";
        add_header Content-Type text/plain;
    }
}
EOF

docker run -d --name nginx-ro -p 8080:80 \
  -v $(pwd)/custom.conf:/etc/nginx/conf.d/default.conf:ro \
  nginx:alpine

curl http://localhost:8080
# → Config personnalisee en lecture seule!

# Tenter de modifier depuis le conteneur → erreur
docker exec nginx-ro sh -c "echo test > /etc/nginx/conf.d/default.conf"
# → Read-only file system ❌

docker rm -f nginx-ro
```
</details>

---

## 🟠 Niveau 3 — Dockerfile Avancé (Exercices 11-15)

---

### Exercice 11 — Optimiser l'ordre des couches

**Objectif** : Comprendre l'impact de l'ordre des instructions sur le cache de build.

**Énoncé** : Comparer deux Dockerfiles et identifier lequel utilise mieux le cache.

<details>
<summary>💡 Correction</summary>

```dockerfile
# ❌ Mauvais : le COPY . . invalide le cache à chaque modification de code
FROM python:3.12-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "app.py"]

# ✅ Bon : les dépendances ne sont réinstallées que si requirements.txt change
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

**Explication** : Quand vous modifiez votre code, le `COPY . .` invalide toutes les couches suivantes. En copiant d'abord `requirements.txt` seul, Docker réutilise le cache pour `pip install` si les dépendances n'ont pas changé.
</details>

---

### Exercice 12 — Multi-stage build

**Objectif** : Réduire la taille d'une image avec un multi-stage build.

**Énoncé** : Créer un programme Go "Hello World", le compiler dans un stage, et l'exécuter dans une image minimale.

<details>
<summary>💡 Correction</summary>

```go
// main.go
package main
import "fmt"
func main() {
    fmt.Println("Hello depuis un multi-stage build ! 🚀")
}
```

```dockerfile
# Build
FROM golang:1.21-alpine AS builder
WORKDIR /app
COPY main.go .
RUN go build -o hello main.go

# Production
FROM alpine:3.19
COPY --from=builder /app/hello /hello
CMD ["/hello"]
```

```bash
docker build -t hello-go .
docker run --rm hello-go
# → Hello depuis un multi-stage build ! 🚀

docker images hello-go
# → ~10 Mo (au lieu de ~300 Mo avec golang:1.21)
```
</details>

---

### Exercice 13 — HEALTHCHECK

**Objectif** : Ajouter un healthcheck à un conteneur.

**Énoncé** : Créer une API Flask avec un endpoint `/health` et configurer un HEALTHCHECK Docker.

<details>
<summary>💡 Correction</summary>

```python
# app.py
from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/")
def home():
    return jsonify(message="Hello Flask Docker!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

```dockerfile
FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY app.py .
EXPOSE 5000
HEALTHCHECK --interval=10s --timeout=5s --retries=3 \
    CMD curl -f http://localhost:5000/health || exit 1
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
CMD ["python", "app.py"]
```

```bash
docker build -t flask-health .
docker run -d --name fh -p 5000:5000 flask-health

# Surveiller le statut
docker ps  # Colonne STATUS → "health: starting" puis "healthy"
docker inspect fh --format='{{.State.Health.Status}}'
# → healthy
```
</details>

---

### Exercice 14 — Utilisateur non-root

**Objectif** : Exécuter un conteneur avec un utilisateur non-root.

**Énoncé** : Modifier un Dockerfile pour créer et utiliser un utilisateur `appuser`. Vérifier avec `whoami`.

<details>
<summary>💡 Correction</summary>

```dockerfile
FROM python:3.12-slim
WORKDIR /app

# Créer l'utilisateur
RUN groupadd -r appuser && useradd -r -g appuser -d /app -s /sbin/nologin appuser

# Installer les dépendances (en root)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code et donner les droits
COPY --chown=appuser:appuser . .

# Passer en non-root
USER appuser

CMD ["python", "app.py"]
```

```bash
docker build -t secure-app .
docker run --rm secure-app whoami
# → appuser ✅ (et non root)
```
</details>

---

### Exercice 15 — ARG vs ENV

**Objectif** : Comprendre la différence entre ARG (build-time) et ENV (runtime).

**Énoncé** : Créer un Dockerfile utilisant ARG pour la version de l'application et ENV pour une config runtime.

<details>
<summary>💡 Correction</summary>

```dockerfile
FROM python:3.12-slim

# ARG : disponible seulement pendant le build
ARG APP_VERSION=1.0.0

# ENV : disponible au build ET au runtime
ENV APP_VERSION=${APP_VERSION}
ENV APP_MODE=production

WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

```python
# app.py
import os
print(f"Version : {os.getenv('APP_VERSION')}")
print(f"Mode : {os.getenv('APP_MODE')}")
```

```bash
# Build avec version par défaut
docker build -t myapp .

# Build avec version personnalisée
docker build --build-arg APP_VERSION=2.0.0 -t myapp:2.0 .

# Runtime : ENV est modifiable
docker run --rm myapp:2.0
# → Version : 2.0.0 / Mode : production

docker run --rm -e APP_MODE=debug myapp:2.0
# → Version : 2.0.0 / Mode : debug
```
</details>

---

## 🔴 Niveau 4 — Docker Compose (Exercices 16-20)

---

### Exercice 16 — Premier docker-compose.yml

**Objectif** : Créer un stack simple avec Compose.

**Énoncé** : Créer un `docker-compose.yml` avec Nginx sur le port 8080.

<details>
<summary>💡 Correction</summary>

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
```

```bash
docker compose up -d
curl http://localhost:8080
docker compose down
```
</details>

---

### Exercice 17 — Compose multi-services

**Objectif** : Orchestrer une API et sa base de données.

**Énoncé** : Créer un Compose avec Python + Redis où Python incrémente un compteur Redis à chaque requête.

<details>
<summary>💡 Correction</summary>

```python
# app.py
from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f'Visites : {count}\n'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

```dockerfile
FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir flask redis
COPY app.py .
CMD ["python", "app.py"]
```

```yaml
services:
  web:
    build: .
    ports: ["5000:5000"]
    depends_on: [redis]
  redis:
    image: redis:7-alpine
```

```bash
docker compose up -d --build
curl http://localhost:5000  # → Visites : 1
curl http://localhost:5000  # → Visites : 2
docker compose down
```
</details>

---

### Exercice 18 — Variables d'environnement avec .env

**Objectif** : Externaliser la configuration avec un fichier `.env`.

**Énoncé** : Modifier l'exercice 17 pour que le port et le message soient configurables via `.env`.

<details>
<summary>💡 Correction</summary>

```bash
# .env
WEB_PORT=5000
WELCOME_MSG=Bienvenue sur mon compteur !
```

```python
# app.py
import os
from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)
msg = os.getenv('WELCOME_MSG', 'Hello')

@app.route('/')
def hello():
    count = cache.incr('hits')
    return f'{msg} — Visite #{count}\n'
```

```yaml
services:
  web:
    build: .
    ports: ["${WEB_PORT}:5000"]
    env_file: [.env]
    depends_on: [redis]
  redis:
    image: redis:7-alpine
```

```bash
docker compose up -d --build
curl http://localhost:5000
# → Bienvenue sur mon compteur ! — Visite #1
```
</details>

---

### Exercice 19 — depends_on avec healthcheck

**Objectif** : S'assurer qu'un service attend que sa dépendance soit réellement prête.

**Énoncé** : Créer un Compose où l'API attend que PostgreSQL soit healthy avant de démarrer.

<details>
<summary>💡 Correction</summary>

```yaml
services:
  api:
    image: python:3.12-slim
    command: >
      bash -c "pip install psycopg2-binary &&
      python -c \"import psycopg2; conn = psycopg2.connect('host=db user=test password=test dbname=test'); print('Connecte a PostgreSQL !'); conn.close()\""
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: test
      POSTGRES_PASSWORD: test
      POSTGRES_DB: test
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U test"]
      interval: 2s
      timeout: 5s
      retries: 10
```

```bash
docker compose up
# → db est "healthy" AVANT que api ne démarre
# → "Connecte a PostgreSQL !" ✅
```
</details>

---

### Exercice 20 — Réseaux dans Compose

**Objectif** : Isoler des services avec des réseaux Compose.

**Énoncé** : Créer 3 services (frontend, api, db). Le frontend peut joindre l'api mais PAS la db directement.

<details>
<summary>💡 Correction</summary>

```yaml
services:
  frontend:
    image: curlimages/curl
    command: ["sleep", "3600"]
    networks: [public]

  api:
    image: nginx:alpine
    networks: [public, private]

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_PASSWORD: test
    networks: [private]

networks:
  public:
  private:
```

```bash
docker compose up -d

# frontend → api : OK ✅
docker compose exec frontend curl http://api
# → Page Nginx

# frontend → db : ÉCHEC ❌
docker compose exec frontend curl --max-time 3 http://db:5432
# → Timeout / Erreur

docker compose down
```
</details>

---

## ⚫ Niveau 5 — Debug et Scénarios Avancés (Exercices 21-25)

---

### Exercice 21 — Déboguer un conteneur qui crashe

**Objectif** : Diagnostiquer pourquoi un conteneur ne démarre pas.

**Énoncé** : Ce Dockerfile a un bug. Trouvez-le et corrigez-le.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN pip install --no-cache-dir flaskk  # Typo !
CMD ["python", "app.py"]
```

<details>
<summary>💡 Correction</summary>

```bash
# 1. Construire → erreur pendant le build
docker build -t buggy .
# → ERROR: Could not find a version that satisfies the requirement flaskk

# 2. Corriger le Dockerfile
# Changer "flaskk" → "flask"

# 3. Si le conteneur crashe au runtime :
docker logs buggy            # Voir l'erreur
docker run -it --entrypoint bash buggy  # Entrer pour déboguer
```

**Approche de debug :**
1. `docker build .` → lire les erreurs de build
2. `docker logs <container>` → lire les erreurs runtime
3. `docker run -it --entrypoint bash <image>` → explorer manuellement
4. `docker inspect <container>` → voir la config
</details>

---

### Exercice 22 — Problème de "Connection refused"

**Objectif** : Résoudre le classique "Connection refused".

**Énoncé** : Cette API Flask ne répond pas sur `http://localhost:5000`. Pourquoi ?

```python
# app.py
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello!"

if __name__ == '__main__':
    app.run(port=5000)  # ❌ Bug ici !
```

<details>
<summary>💡 Correction</summary>

```python
# Problème : Flask écoute sur 127.0.0.1 (localhost du conteneur)
# Le port est mappé mais le serveur refuse les connexions externes

# Solution : écouter sur toutes les interfaces
app.run(host='0.0.0.0', port=5000)  # ✅
```

**Règle d'or** : dans un conteneur, un serveur doit **toujours** écouter sur `0.0.0.0` et non `127.0.0.1`.
</details>

---

### Exercice 23 — Compose avec build conditionnel

**Objectif** : Utiliser des profiles et des overrides.

**Énoncé** : Créer un Compose avec un service `monitoring` qui ne se lance qu'en production.

<details>
<summary>💡 Correction</summary>

```yaml
# docker-compose.yml
services:
  api:
    image: nginx:alpine
    ports: ["8080:80"]

  monitoring:
    image: prom/prometheus:latest
    ports: ["9090:9090"]
    profiles: ["production"]
```

```bash
# Dev : sans monitoring
docker compose up -d
docker compose ps  # → seulement api

# Prod : avec monitoring
docker compose --profile production up -d
docker compose ps  # → api + monitoring

docker compose --profile production down
```
</details>

---

### Exercice 24 — Optimiser la taille d'image

**Objectif** : Réduire drastiquement la taille d'une image.

**Énoncé** : Cette image fait 1.2 Go. Ramenez-la sous 200 Mo.

```dockerfile
FROM python:3.12
WORKDIR /app
RUN apt-get update && apt-get install -y vim nano curl wget git
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

<details>
<summary>💡 Correction</summary>

```dockerfile
# Multi-stage + slim + nettoyage
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY . .
USER nobody
CMD ["python", "app.py"]
```

**Optimisations appliquées :**
1. `python:3.12-slim` au lieu de `python:3.12` (−800 Mo)
2. Suppression de `vim, nano, wget, git` (inutiles en prod)
3. `--no-cache-dir` pour pip (−50 Mo)
4. Multi-stage : le `gcc` du builder n'est pas dans l'image finale
</details>

---

### Exercice 25 — Stack complète : Flask + PostgreSQL + Redis + Nginx

**Objectif** : Créer une architecture de production complète.

**Énoncé** : Créer un stack avec :
- Flask (API)
- PostgreSQL (données)
- Redis (cache)
- Nginx (reverse proxy)
- Healthchecks sur tous les services
- Volumes persistants

<details>
<summary>💡 Correction</summary>

```yaml
# docker-compose.yml
services:
  nginx:
    image: nginx:alpine
    ports: ["80:80"]
    volumes:
      - ./nginx.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on: [api]
    networks: [frontend]
    restart: unless-stopped

  api:
    build: ./api
    environment:
      DATABASE_URL: postgresql://user:pass@db:5432/app
      REDIS_URL: redis://redis:6379/0
    depends_on:
      db: { condition: service_healthy }
      redis: { condition: service_healthy }
    networks: [frontend, backend]
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 10s
      timeout: 5s
      retries: 3

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: app
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks: [backend]
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes: [redisdata:/data]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks: [backend]
    restart: unless-stopped

volumes:
  pgdata:
  redisdata:

networks:
  frontend:
  backend:
```

```nginx
# nginx.conf
upstream api { server api:5000; }
server {
    listen 80;
    location / {
        proxy_pass http://api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
docker compose up -d --build
curl http://localhost          # → Via Nginx → API
docker compose ps              # → Tous "healthy"
docker compose down            # → Stopper
docker compose down -v         # → Stopper + supprimer données
```
</details>

---

## 📊 Grille de progression

| # | Exercice | Concepts |
|---|----------|----------|
| 1 | Premier conteneur | `run`, `stop`, `rm` |
| 2 | Explorer un conteneur | `run -it`, `exec` |
| 3 | Premier Dockerfile | `FROM`, `COPY`, `CMD` |
| 4 | Variables d'environnement | `ENV`, `-e` |
| 5 | Exposer un port | `EXPOSE`, `-p` |
| 6 | Bind mount | `-v ./local:/conteneur` |
| 7 | Volume nommé | `-v nom:/data`, persistance |
| 8 | Réseau personnalisé | `network create`, DNS |
| 9 | Isolation réseau | Réseaux multiples |
| 10 | Volume lecture seule | `:ro` |
| 11 | Optimiser le cache | Ordre des `COPY` |
| 12 | Multi-stage build | `AS builder`, `--from=` |
| 13 | HEALTHCHECK | `HEALTHCHECK CMD` |
| 14 | Utilisateur non-root | `USER appuser` |
| 15 | ARG vs ENV | Build-time vs runtime |
| 16 | Premier Compose | `services`, `ports` |
| 17 | Compose multi-services | `depends_on`, multi-conteneurs |
| 18 | Variables .env | `env_file`, `${VAR}` |
| 19 | depends_on + healthy | `condition: service_healthy` |
| 20 | Réseaux Compose | Isolation, `networks` |
| 21 | Debug crashs | `logs`, `inspect`, `--entrypoint` |
| 22 | Connection refused | `0.0.0.0` vs `127.0.0.1` |
| 23 | Profiles | `profiles`, overrides |
| 24 | Optimisation taille | Multi-stage, slim, nettoyage |
| 25 | Stack complète | Architecture production |

---

> 🎉 **Félicitations !** Vous avez terminé les 25 exercices. Vous maîtrisez maintenant Docker et Docker Compose du niveau débutant à avancé.
