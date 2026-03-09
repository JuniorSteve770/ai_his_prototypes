# 🚀 Document 3 — Projet 1 Guidé : FastAPI + PostgreSQL avec Docker Compose

> Construire une API REST complète avec base de données, étape par étape

---

## Objectif du projet

Créer une application **FastAPI** connectée à une base **PostgreSQL**, le tout orchestré avec **Docker Compose**. L'API permet de gérer une liste de tâches (to-do list) avec opérations CRUD.

---

## Arborescence du projet

```
projet1_fastapi_postgres/
├── docker-compose.yml          # Orchestration des services
├── .env                        # Variables d'environnement
├── .dockerignore               # Exclusions de build
├── api/
│   ├── Dockerfile              # Image de l'API
│   ├── requirements.txt        # Dépendances Python
│   ├── main.py                 # Point d'entrée FastAPI
│   ├── database.py             # Connexion à la BDD
│   ├── models.py               # Modèles SQLAlchemy
│   └── schemas.py              # Schémas Pydantic
└── init-db/
    └── init.sql                # Script d'initialisation de la BDD
```

---

## Étape 1 : Fichier `.env`

```bash
# .env
POSTGRES_USER=fastapi_user
POSTGRES_PASSWORD=fastapi_secret_2024
POSTGRES_DB=todoapp
POSTGRES_HOST=db
POSTGRES_PORT=5432

API_PORT=8000
```

> 💡 Ce fichier **NE DOIT PAS** être commité dans Git. Ajoutez `.env` dans votre `.gitignore`.

---

## Étape 2 : Fichier `.dockerignore`

```
# .dockerignore
__pycache__
*.pyc
.git
.gitignore
.env
*.md
.vscode
.pytest_cache
venv
.mypy_cache
```

---

## Étape 3 : Script d'initialisation SQL

```sql
-- init-db/init.sql
-- Ce script est exécuté automatiquement au premier démarrage de PostgreSQL

CREATE TABLE IF NOT EXISTS todos (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Données de test
INSERT INTO todos (title, description, completed) VALUES
    ('Apprendre Docker', 'Suivre le cours complet sur Docker et Docker Compose', false),
    ('Créer une API', 'Construire une API REST avec FastAPI', false),
    ('Déployer en production', 'Mettre en place le CI/CD et le déploiement', false);
```

---

## Étape 4 : Dépendances Python

```
# api/requirements.txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
pydantic==2.5.3
```

---

## Étape 5 : Connexion à la base de données

```python
# api/database.py
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Construction de l'URL depuis les variables d'environnement
POSTGRES_USER = os.getenv("POSTGRES_USER", "fastapi_user")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "fastapi_secret_2024")
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "db")  # "db" = nom du service Compose
POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
POSTGRES_DB = os.getenv("POSTGRES_DB", "todoapp")

DATABASE_URL = (
    f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
    f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
)

# Création du moteur SQLAlchemy
engine = create_engine(DATABASE_URL)

# Session locale
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base pour les modèles
Base = declarative_base()


def get_db():
    """
    Générateur de session de base de données.
    Utilisé comme dépendance FastAPI (Depends).
    Ferme automatiquement la session après utilisation.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**Explications :**
- `POSTGRES_HOST = "db"` → correspond au **nom du service** dans `docker-compose.yml`. Docker résout automatiquement ce nom en adresse IP interne.
- `get_db()` → un **générateur** qui fournit une session et la ferme proprement, utilisé avec `Depends()` de FastAPI.

---

## Étape 6 : Modèles SQLAlchemy

```python
# api/models.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from database import Base


class Todo(Base):
    """
    Modèle SQLAlchemy pour la table 'todos'.
    Représente une tâche dans la base de données.
    """
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
```

---

## Étape 7 : Schémas Pydantic

```python
# api/schemas.py
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class TodoBase(BaseModel):
    """Schéma de base pour un Todo (champs communs)."""
    title: str = Field(..., min_length=1, max_length=200, description="Titre de la tâche")
    description: Optional[str] = Field(None, description="Description détaillée")
    completed: bool = Field(False, description="Statut de complétion")


class TodoCreate(TodoBase):
    """Schéma pour la création d'un Todo (entrée)."""
    pass


class TodoUpdate(BaseModel):
    """Schéma pour la mise à jour partielle d'un Todo."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    completed: Optional[bool] = None


class TodoResponse(TodoBase):
    """Schéma de réponse pour un Todo (sortie)."""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Permet la conversion depuis un objet SQLAlchemy
```

---

## Étape 8 : Application FastAPI

```python
# api/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db, engine, Base
from models import Todo
from schemas import TodoCreate, TodoUpdate, TodoResponse

# Créer les tables si elles n'existent pas
Base.metadata.create_all(bind=engine)

# Initialisation de l'application
app = FastAPI(
    title="📝 Todo API",
    description="API de gestion de tâches avec FastAPI + PostgreSQL + Docker",
    version="1.0.0",
)


# ==================== ROUTES ====================

@app.get("/health", tags=["Santé"])
def health_check():
    """Vérification de la santé de l'API."""
    return {"status": "healthy", "service": "todo-api"}


@app.get("/todos", response_model=List[TodoResponse], tags=["Todos"])
def get_all_todos(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Récupérer toutes les tâches avec pagination."""
    todos = db.query(Todo).offset(skip).limit(limit).all()
    return todos


@app.get("/todos/{todo_id}", response_model=TodoResponse, tags=["Todos"])
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    """Récupérer une tâche par son ID."""
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tâche #{todo_id} introuvable"
        )
    return todo


@app.post(
    "/todos",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Todos"]
)
def create_todo(todo_data: TodoCreate, db: Session = Depends(get_db)):
    """Créer une nouvelle tâche."""
    new_todo = Todo(**todo_data.model_dump())
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


@app.put("/todos/{todo_id}", response_model=TodoResponse, tags=["Todos"])
def update_todo(
    todo_id: int,
    todo_data: TodoUpdate,
    db: Session = Depends(get_db)
):
    """Mettre à jour une tâche existante (mise à jour partielle)."""
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tâche #{todo_id} introuvable"
        )

    update_data = todo_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)
    return todo


@app.delete(
    "/todos/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Todos"]
)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    """Supprimer une tâche."""
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tâche #{todo_id} introuvable"
        )
    db.delete(todo)
    db.commit()


@app.get("/todos/stats/summary", tags=["Statistiques"])
def get_stats(db: Session = Depends(get_db)):
    """Obtenir les statistiques des tâches."""
    total = db.query(Todo).count()
    completed = db.query(Todo).filter(Todo.completed == True).count()
    pending = total - completed
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": f"{(completed / total * 100):.1f}%" if total > 0 else "0%"
    }
```

---

## Étape 9 : Dockerfile de l'API

```dockerfile
# api/Dockerfile

# === Étape 1 : Installation des dépendances ===
FROM python:3.12-slim AS builder

WORKDIR /app

# Installer les dépendances système nécessaires à psycopg2
RUN apt-get update && \
    apt-get install -y --no-install-recommends gcc libpq-dev && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# === Étape 2 : Image de production ===
FROM python:3.12-slim

# Installer libpq pour le runtime PostgreSQL
RUN apt-get update && \
    apt-get install -y --no-install-recommends libpq5 curl && \
    rm -rf /var/lib/apt/lists/*

# Créer un utilisateur non-root
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# Copier les dépendances depuis le builder
COPY --from=builder /install /usr/local

# Copier le code source
COPY --chown=appuser:appuser . .

# Passer en utilisateur non-root
USER appuser

# Documenter le port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --retries=3 --start-period=10s \
    CMD curl -f http://localhost:8000/health || exit 1

# Commande de démarrage
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Explications :**
- **Multi-stage build** : le `builder` installe gcc et compile les dépendances ; l'image finale ne contient que le minimum.
- **Utilisateur non-root** : sécurité renforcée.
- **HEALTHCHECK** : Docker sait si l'API est fonctionnelle.
- **curl** dans l'image finale : nécessaire pour le healthcheck.

---

## Étape 10 : Docker Compose

```yaml
# docker-compose.yml

services:
  # ============================================
  # Service API : FastAPI
  # ============================================
  api:
    build:
      context: ./api
      dockerfile: Dockerfile
    container_name: todo_api
    ports:
      - "${API_PORT:-8000}:8000"
    environment:
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_HOST=db           # Nom du service PostgreSQL
      - POSTGRES_PORT=5432
    depends_on:
      db:
        condition: service_healthy  # Attend que la BDD soit prête
    networks:
      - app_network
    restart: unless-stopped

  # ============================================
  # Service Base de données : PostgreSQL
  # ============================================
  db:
    image: postgres:16-alpine
    container_name: todo_db
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}
    volumes:
      - pgdata:/var/lib/postgresql/data             # Persistance des données
      - ./init-db/init.sql:/docker-entrypoint-initdb.d/init.sql  # Init automatique
    ports:
      - "5432:5432"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 5s
      timeout: 5s
      retries: 5
      start_period: 10s
    networks:
      - app_network
    restart: unless-stopped

  # ============================================
  # Service Adminer : Interface web pour la BDD
  # ============================================
  adminer:
    image: adminer:latest
    container_name: todo_adminer
    ports:
      - "8080:8080"
    depends_on:
      - db
    networks:
      - app_network
    profiles:
      - debug                      # N'est lancé qu'avec --profile debug

# ============================================
# Volumes persistants
# ============================================
volumes:
  pgdata:
    driver: local

# ============================================
# Réseaux
# ============================================
networks:
  app_network:
    driver: bridge
```

**Explications détaillées :**

| Élément | Rôle |
|---------|------|
| `depends_on` + `service_healthy` | L'API ne démarre que quand Postgres répond |
| `pgdata:/var/lib/postgresql/data` | Les données persistent même si on fait `docker compose down` |
| `init.sql` monté dans `docker-entrypoint-initdb.d/` | PostgreSQL exécute ce script automatiquement au **premier** démarrage uniquement |
| `profiles: [debug]` | Adminer ne se lance que si on ajoute `--profile debug` |
| `app_network` | Tous les services communiquent entre eux par leur nom |

---

## Étape 11 : Lancer et tester

### Lancer le projet

```bash
# Depuis la racine du projet (là où se trouve docker-compose.yml)

# 1. Lancer en mode détaché
docker compose up -d --build

# 2. Vérifier que tout est lancé
docker compose ps

# Résultat attendu :
# NAME          SERVICE   STATUS    PORTS
# todo_api      api       healthy   0.0.0.0:8000->8000/tcp
# todo_db       db        healthy   0.0.0.0:5432->5432/tcp
```

### Vérifier les logs

```bash
# Tous les logs
docker compose logs

# Suivre les logs de l'API en temps réel
docker compose logs -f api
```

### Tester l'API

```bash
# 1. Health check
curl http://localhost:8000/health
# → {"status":"healthy","service":"todo-api"}

# 2. Lister les tâches (les données de init.sql devraient apparaître)
curl http://localhost:8000/todos
# → [{"id":1,"title":"Apprendre Docker",...}, ...]

# 3. Créer une tâche
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Tester mon API Docker", "description": "Premier test depuis le terminal"}'
# → {"id":4,"title":"Tester mon API Docker",...}

# 4. Mettre à jour une tâche
curl -X PUT http://localhost:8000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
# → {"id":1,"title":"Apprendre Docker","completed":true,...}

# 5. Supprimer une tâche
curl -X DELETE http://localhost:8000/todos/3
# → (204 No Content)

# 6. Statistiques
curl http://localhost:8000/todos/stats/summary
# → {"total":3,"completed":1,"pending":2,"completion_rate":"33.3%"}
```

### Accéder à la documentation interactive

Ouvrez votre navigateur :

- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

> 💡 FastAPI génère automatiquement cette documentation interactive à partir de vos annotations de type.

### Lancer avec Adminer (debug)

```bash
# Lancer avec l'interface d'admin de la BDD
docker compose --profile debug up -d

# Accéder à Adminer
# http://localhost:8080
# Système : PostgreSQL
# Serveur : db
# Utilisateur : fastapi_user
# Mot de passe : fastapi_secret_2024
# Base : todoapp
```

---

## Étape 12 : Commandes de gestion

```bash
# Arrêter tous les services
docker compose down

# Arrêter et supprimer les volumes (reset complet)
docker compose down -v

# Reconstruire l'API après modification du code
docker compose build api
docker compose up -d api

# Ou en une seule commande
docker compose up -d --build api

# Ouvrir un shell dans l'API
docker compose exec api bash

# Ouvrir un shell PostgreSQL
docker compose exec db psql -U fastapi_user -d todoapp

# Vérifier la taille des images
docker images | grep todo

# Vérifier les volumes
docker volume ls | grep pgdata
```

---

## Étape 13 : Vérifier la persistance des données

```bash
# 1. Créer une tâche
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Test de persistance"}'

# 2. Stopper tout (SANS -v pour garder les volumes)
docker compose down

# 3. Relancer
docker compose up -d

# 4. Vérifier que la tâche est toujours là
curl http://localhost:8000/todos
# → La tâche "Test de persistance" doit apparaître ✅

# ⚠️ Si on fait `docker compose down -v`, les données sont PERDUES
```

---

## Récapitulatif des concepts utilisés

| Concept Docker | Utilisé dans ce projet |
|----------------|----------------------|
| **Dockerfile** | Construction de l'image API |
| **Multi-stage build** | Réduction de taille d'image |
| **docker-compose.yml** | Orchestration API + BDD + Adminer |
| **Volumes nommés** | Persistance PostgreSQL |
| **Bind mount** | Script d'initialisation SQL |
| **Réseaux** | Communication entre services |
| **Variables d'environnement** | Configuration via `.env` |
| **Healthcheck** | Vérification de disponibilité |
| **depends_on + condition** | Ordre de démarrage |
| **Profils** | Services optionnels (Adminer) |
| **Utilisateur non-root** | Sécurité du conteneur API |

---

> 📖 **Prochain document** : [Document 4 — Projet 2 avancé](./04_projet2_production.md)
