# 🏭 Document 4 — Projet 2 Avancé : Stack Production avec Docker Compose

> Architecture multi-environnement (dev/prod), secrets, Nginx reverse proxy, monitoring

---

## Objectif du projet

Construire une stack complète orientée **production** avec :
- **FastAPI** (backend) + **PostgreSQL** (base de données) + **Redis** (cache)
- **Nginx** (reverse proxy)
- **Séparation dev / prod** (override files)
- **Bonnes pratiques** de sécurité et d'optimisation

---

## Arborescence du projet

```
projet2_production/
├── docker-compose.yml              # Config de base
├── docker-compose.override.yml     # Surcharges développement (auto-chargé)
├── docker-compose.prod.yml         # Surcharges production
├── .env.dev / .env.prod / .env.example
├── .dockerignore / .gitignore
├── api/
│   ├── Dockerfile                  # Multi-stage : dev + prod
│   ├── requirements/
│   │   ├── base.txt                # Dépendances communes
│   │   ├── dev.txt                 # Dépendances dev (pytest, etc.)
│   │   └── prod.txt                # Dépendances prod (gunicorn)
│   ├── main.py / config.py / database.py / cache.py
│   ├── models.py / schemas.py
│   └── tests/test_main.py
├── nginx/
│   ├── nginx.conf
│   └── conf.d/default.conf
└── scripts/
    ├── wait-for-it.sh
    └── entrypoint.sh
```

---

## 1. Fichiers d'environnement

### `.env.example` (à commiter)
```bash
POSTGRES_USER=app_user
POSTGRES_PASSWORD=CHANGEME
POSTGRES_DB=myapp
REDIS_URL=redis://redis:6379/0
APP_ENV=development
APP_SECRET_KEY=CHANGEME
APP_PORT=8000
API_WORKERS=1
LOG_LEVEL=debug
NGINX_PORT=80
```

### `.env.dev`
```bash
POSTGRES_USER=dev_user
POSTGRES_PASSWORD=dev_password_123
POSTGRES_DB=myapp_dev
REDIS_URL=redis://redis:6379/0
APP_ENV=development
APP_SECRET_KEY=dev-secret-not-for-prod
APP_PORT=8000
API_WORKERS=1
LOG_LEVEL=debug
```

### `.env.prod`
```bash
POSTGRES_USER=prod_user
POSTGRES_PASSWORD=Pr0d_$uper_S3cure!2024
POSTGRES_DB=myapp_prod
REDIS_URL=redis://redis:6379/0
APP_ENV=production
APP_SECRET_KEY=a1b2c3d4e5f6-prod-key-very-long
API_WORKERS=4
LOG_LEVEL=warning
NGINX_PORT=80
```

---

## 2. Dépendances séparées

```
# api/requirements/base.txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
pydantic-settings==2.1.0
redis==5.0.1

# api/requirements/dev.txt
-r base.txt
pytest==7.4.4
httpx==0.26.0
black==24.1.0

# api/requirements/prod.txt
-r base.txt
gunicorn==21.2.0
```

---

## 3. Configuration centralisée

```python
# api/config.py
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    app_env: str = "development"
    app_secret_key: str = "changeme"
    api_workers: int = 1
    postgres_user: str = "app_user"
    postgres_password: str = "changeme"
    postgres_host: str = "db"
    postgres_port: int = 5432
    postgres_db: str = "myapp"
    redis_url: str = "redis://redis:6379/0"

    @property
    def database_url(self) -> str:
        return (
            f"postgresql://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    @property
    def is_production(self) -> bool:
        return self.app_env == "production"

@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

---

## 4. Cache Redis

```python
# api/cache.py
import redis
from config import get_settings

redis_client = redis.from_url(get_settings().redis_url, decode_responses=True)

def get_cached(key: str) -> str | None:
    return redis_client.get(key)

def set_cached(key: str, value: str, ttl: int = 300) -> None:
    redis_client.set(key, value, ex=ttl)

def invalidate_cache(pattern: str = "*") -> None:
    for key in redis_client.scan_iter(match=pattern):
        redis_client.delete(key)
```

---

## 5. Dockerfile multi-cible

```dockerfile
# api/Dockerfile

# === Base commune ===
FROM python:3.12-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev curl && \
    rm -rf /var/lib/apt/lists/*
COPY requirements/ requirements/

# === Développement ===
FROM base AS development
RUN pip install --no-cache-dir -r requirements/dev.txt
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# === Production ===
FROM base AS production
RUN pip install --no-cache-dir -r requirements/prod.txt
RUN groupadd -r appuser && useradd -r -g appuser appuser
COPY --chown=appuser:appuser . .
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1
CMD ["gunicorn", "main:app", "-w", "4", "-k", "uvicorn.workers.UvicornWorker", \
     "--bind", "0.0.0.0:8000", "--access-logfile", "-"]
```

**Points clés :**
- **`development`** : pas de COPY du code (monté en volume), hot-reload, root autorisé
- **`production`** : code copié, utilisateur non-root, Gunicorn multi-workers

---

## 6. Configuration Nginx

```nginx
# nginx/conf.d/default.conf
upstream api_backend { server api:8000; }

server {
    listen 80;
    server_name localhost;

    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    client_max_body_size 10M;

    location / {
        proxy_pass http://api_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /nginx-health {
        access_log off;
        return 200 "OK";
    }
}
```

---

## 7. Docker Compose — Base

```yaml
# docker-compose.yml
services:
  api:
    build:
      context: ./api
      dockerfile: Dockerfile
    container_name: myapp_api
    environment:
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_HOST=db
      - REDIS_URL=${REDIS_URL}
      - APP_ENV=${APP_ENV}
      - APP_SECRET_KEY=${APP_SECRET_KEY}
    depends_on:
      db: { condition: service_healthy }
      redis: { condition: service_healthy }
    networks: [backend]

  db:
    image: postgres:16-alpine
    container_name: myapp_db
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes: [pgdata:/var/lib/postgresql/data]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER}"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks: [backend]

  redis:
    image: redis:7-alpine
    container_name: myapp_redis
    command: redis-server --appendonly yes --maxmemory 256mb
    volumes: [redisdata:/data]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 5s
      retries: 5
    networks: [backend]

volumes:
  pgdata:
  redisdata:

networks:
  backend:
  frontend:
```

---

## 8. Docker Compose — Override Dev (auto-chargé)

```yaml
# docker-compose.override.yml
services:
  api:
    build: { target: development }
    ports: ["${APP_PORT:-8000}:8000"]
    volumes: [./api:/app]
    environment: [LOG_LEVEL=debug]
  db:
    ports: ["5432:5432"]
  redis:
    ports: ["6379:6379"]
  adminer:
    image: adminer:latest
    ports: ["8080:8080"]
    depends_on: [db]
    networks: [backend]
```

---

## 9. Docker Compose — Production

```yaml
# docker-compose.prod.yml
services:
  api:
    build: { target: production }
    restart: always
    networks: [backend, frontend]
    deploy:
      resources:
        limits: { cpus: "1.0", memory: 512M }
  db:
    restart: always
    deploy:
      resources:
        limits: { cpus: "1.0", memory: 1G }
  redis:
    restart: always
  nginx:
    image: nginx:alpine
    container_name: myapp_nginx
    ports: ["${NGINX_PORT:-80}:80"]
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./nginx/conf.d:/etc/nginx/conf.d:ro
    depends_on: [api]
    networks: [frontend]
    restart: always
```

---

## 10. Commandes de lancement

```bash
# === DÉVELOPPEMENT (auto : base + override) ===
docker compose --env-file .env.dev up -d --build
# → API: localhost:8000 | Adminer: localhost:8080

# === PRODUCTION (explicite : base + prod) ===
docker compose -f docker-compose.yml -f docker-compose.prod.yml \
  --env-file .env.prod up -d --build
# → App via Nginx: localhost:80

# Lancer les tests
docker compose exec api pytest tests/ -v

# Backup de la BDD
docker compose exec db pg_dump -U ${POSTGRES_USER} ${POSTGRES_DB} > backup.sql

# Restore
cat backup.sql | docker compose exec -T db psql -U ${POSTGRES_USER} ${POSTGRES_DB}
```

---

## Checklist de mise en production

| ✅ | Vérification |
|----|-------------|
| ☐ | `.env.prod` avec mots de passe forts, dans `.gitignore` |
| ☐ | Multi-stage build, target `production` |
| ☐ | Utilisateur non-root dans le conteneur API |
| ☐ | Nginx en reverse proxy, pas d'accès direct à l'API |
| ☐ | Ports DB et Redis non exposés en prod |
| ☐ | `restart: always` sur tous les services |
| ☐ | Limites de ressources (CPU, RAM) |
| ☐ | Healthchecks sur tous les services |
| ☐ | Volumes nommés pour la persistance |
| ☐ | Backups automatisés |
| ☐ | Images scannées (Docker Scout / Trivy) |
| ☐ | SSL/TLS configuré (Let's Encrypt) |

---

> 📖 **Prochain document** : [Document 5 — Cas pratiques](./05_cas_pratiques_exercices.md)
