# 📘 Document 1 — Cours Complet : Docker + Docker Compose

> De zéro à avancé — Guide progressif et pratique

---

## Table des matières

1. [Introduction à Docker](#1-introduction-à-docker)
2. [Installation](#2-installation)
3. [Concepts fondamentaux](#3-concepts-fondamentaux)
4. [Les commandes essentielles Docker](#4-les-commandes-essentielles-docker)
5. [Le Dockerfile en détail](#5-le-dockerfile-en-détail)
6. [Les volumes](#6-les-volumes)
7. [Les réseaux Docker](#7-les-réseaux-docker)
8. [Docker Compose — Introduction](#8-docker-compose--introduction)
9. [Docker Compose — Syntaxe avancée](#9-docker-compose--syntaxe-avancée)
10. [Multi-stage builds](#10-multi-stage-builds)
11. [Sécurité](#11-sécurité)
12. [Optimisation des images](#12-optimisation-des-images)
13. [Erreurs fréquentes et solutions](#13-erreurs-fréquentes-et-solutions)
14. [Bonnes pratiques récapitulatives](#14-bonnes-pratiques-récapitulatives)

---

## 1. Introduction à Docker

### Qu'est-ce que Docker ?

**Docker** est une plateforme de **conteneurisation** qui permet d'empaqueter une application avec toutes ses dépendances (bibliothèques, runtime, fichiers de config) dans une unité standardisée appelée **conteneur**.

### Analogie simple

| Concept | Analogie |
|---------|----------|
| **Image Docker** | Une recette de cuisine — les instructions pour construire quelque chose |
| **Conteneur** | Le plat cuisiné — le résultat vivant de la recette |
| **Dockerfile** | Le livre de recettes — les étapes détaillées |
| **Docker Hub** | Le supermarché de recettes — un registre public d'images |
| **Volume** | Le réfrigérateur — stockage persistant en dehors du conteneur |

### Pourquoi Docker ?

- ✅ **"Ça marche sur ma machine"** → ça marcherait partout
- ✅ **Isolation** : chaque conteneur est indépendant
- ✅ **Reproductibilité** : même environnement en dev, test et prod
- ✅ **Légèreté** : un conteneur partage le noyau de l'OS (contrairement à une VM)
- ✅ **Scalabilité** : lancer 10 conteneurs identiques en secondes

### Docker vs Machine Virtuelle

```
┌──────────────────────────────────┐    ┌──────────────────────────────────┐
│        Machine Virtuelle         │    │           Conteneur              │
├──────────────────────────────────┤    ├──────────────────────────────────┤
│  App A    │  App B    │  App C   │    │  App A    │  App B    │  App C   │
│  Libs A   │  Libs B   │  Libs C  │    │  Libs A   │  Libs B   │  Libs C  │
│  OS Guest │  OS Guest │  OS Guest│    │     Docker Engine               │
│        Hyperviseur               │    │        OS Hôte (noyau partagé)  │
│        OS Hôte                   │    │        Matériel                  │
│        Matériel                  │    └──────────────────────────────────┘
└──────────────────────────────────┘
```

| | VM | Conteneur |
|---|---|---|
| **Démarrage** | Minutes | Secondes |
| **Taille** | Go | Mo |
| **Isolation** | Complète (OS entier) | Processus (noyau partagé) |
| **Performance** | Overhead significatif | Quasi-native |

---

## 2. Installation

> 💡 **Note** : Pour un guide détaillé étape par étape (Windows, Mac, Linux) et la configuration post-installation, veuillez consulter le **[Document 0 — Guide d'Installation et Configuration](./00_Installation_Configuration.md)**.

Une fois Docker installé, vérifiez que tout fonctionne :

```bash
docker --version
docker compose version
docker run hello-world
```

## 3. Concepts fondamentaux

### 3.1 Image

Une **image** est un modèle en lecture seule contenant le système de fichiers et la configuration nécessaire pour exécuter une application.

- Construite à partir d'un **Dockerfile**
- Composée de **couches (layers)** empilées
- Identifiée par un **tag** : `nom:tag` (ex: `python:3.12-slim`)

```bash
# Télécharger une image depuis Docker Hub
docker pull python:3.12-slim

# Lister les images locales
docker images
```

### 3.2 Conteneur

Un **conteneur** est une instance active d'une image. C'est un processus isolé qui s'exécute sur la machine hôte.

```bash
# Lancer un conteneur interactif
docker run -it python:3.12-slim bash

# Lancer un conteneur en arrière-plan (détaché)
docker run -d --name mon_app nginx

# Lister les conteneurs actifs
docker ps

# Lister tous les conteneurs (y compris stoppés)
docker ps -a
```

### 3.3 Registre (Registry)

Un **registre** est un serveur de stockage d'images Docker.

| Registre | Description |
|----------|-------------|
| **Docker Hub** | Registre public par défaut |
| **GitHub Container Registry** (ghcr.io) | Registre GitHub |
| **AWS ECR** | Registre privé Amazon |
| **Google Artifact Registry** | Registre Google Cloud |
| **Harbor** | Registre open source auto-hébergé |

### 3.4 Couches (Layers)

Chaque instruction du Dockerfile crée une **couche**. Docker utilise un **cache** : si une couche n'a pas changé, elle est réutilisée.

```dockerfile
FROM python:3.12-slim          # Couche 1 : image de base
WORKDIR /app                   # Couche 2 : définir le répertoire
COPY requirements.txt .        # Couche 3 : copier les dépendances
RUN pip install -r requirements.txt  # Couche 4 : installer
COPY . .                       # Couche 5 : copier l'application
```

> 💡 **Astuce** : Placer les éléments qui changent le MOINS souvent en haut du Dockerfile pour maximiser le cache.

---

## 4. Les commandes essentielles Docker

### 4.1 Gestion des images

```bash
# Construire une image
docker build -t mon_app:1.0 .

# Construire avec un Dockerfile spécifique
docker build -f Dockerfile.prod -t mon_app:prod .

# Lister les images
docker images

# Supprimer une image
docker rmi mon_app:1.0

# Supprimer toutes les images non utilisées
docker image prune -a

# Taguer une image
docker tag mon_app:1.0 monregistry.io/mon_app:1.0

# Pousser sur un registre
docker push monregistry.io/mon_app:1.0

# Inspecter une image (couches, config)
docker inspect mon_app:1.0

# Voir l'historique des couches
docker history mon_app:1.0
```

### 4.2 Gestion des conteneurs

```bash
# Lancer un conteneur
docker run -d --name api -p 8000:8000 mon_app:1.0

# Stopper
docker stop api

# Redémarrer
docker restart api

# Supprimer (doit être stoppé)
docker rm api

# Forcer la suppression
docker rm -f api

# Voir les logs
docker logs api
docker logs -f api          # Suivre en temps réel
docker logs --tail 50 api   # Les 50 dernières lignes

# Exécuter une commande dans un conteneur actif
docker exec -it api bash
docker exec api ls /app

# Copier des fichiers entre hôte et conteneur
docker cp api:/app/data.json ./data.json
docker cp ./config.yaml api:/app/config.yaml

# Voir les stats (CPU, RAM, réseau)
docker stats

# Voir les processus dans un conteneur
docker top api
```

### 4.3 Nettoyage

```bash
# Supprimer tout ce qui est inutilisé (conteneurs, images, réseaux, cache)
docker system prune -a

# Voir l'espace disque utilisé
docker system df
```

---

## 5. Le Dockerfile en détail

### 5.1 Structure de base

```dockerfile
# Image de base
FROM python:3.12-slim

# Métadonnées
LABEL maintainer="dev@example.com"
LABEL version="1.0"

# Variables d'environnement
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Répertoire de travail
WORKDIR /app

# Copier et installer les dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code source
COPY . .

# Exposer un port (documentation uniquement)
EXPOSE 8000

# Commande de démarrage
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 5.2 Instructions Dockerfile — Référence complète

| Instruction | Description | Exemple |
|-------------|-------------|---------|
| `FROM` | Image de base | `FROM python:3.12-slim` |
| `WORKDIR` | Définit le répertoire de travail | `WORKDIR /app` |
| `COPY` | Copie des fichiers depuis l'hôte | `COPY . .` |
| `ADD` | Comme COPY + décompression d'archives + URL | `ADD app.tar.gz /app` |
| `RUN` | Exécute une commande pendant le build | `RUN pip install flask` |
| `CMD` | Commande par défaut au démarrage | `CMD ["python", "app.py"]` |
| `ENTRYPOINT` | Point d'entrée fixe | `ENTRYPOINT ["python"]` |
| `ENV` | Variable d'environnement | `ENV APP_ENV=production` |
| `ARG` | Variable de build uniquement | `ARG VERSION=1.0` |
| `EXPOSE` | Documente le port utilisé | `EXPOSE 8000` |
| `VOLUME` | Déclare un point de montage | `VOLUME /data` |
| `USER` | Change l'utilisateur | `USER appuser` |
| `HEALTHCHECK` | Vérifie la santé du conteneur | voir ci-dessous |
| `LABEL` | Métadonnées | `LABEL version="1.0"` |

### 5.3 CMD vs ENTRYPOINT

```dockerfile
# CMD seul — facilement remplaçable
CMD ["python", "app.py"]
# docker run mon_image            → python app.py
# docker run mon_image bash       → bash (CMD remplacé)

# ENTRYPOINT seul — point d'entrée fixe
ENTRYPOINT ["python"]
# docker run mon_image app.py     → python app.py
# docker run mon_image test.py    → python test.py

# ENTRYPOINT + CMD — combo recommandé
ENTRYPOINT ["python"]
CMD ["app.py"]
# docker run mon_image            → python app.py
# docker run mon_image test.py    → python test.py (CMD remplacé)
```

### 5.4 HEALTHCHECK

```dockerfile
HEALTHCHECK --interval=30s --timeout=10s --retries=3 --start-period=5s \
  CMD curl -f http://localhost:8000/health || exit 1
```

### 5.5 Le fichier .dockerignore

Comme `.gitignore`, il exclut des fichiers du contexte de build :

```
# .dockerignore
__pycache__
*.pyc
.git
.gitignore
.env
*.md
.vscode
node_modules
.pytest_cache
venv
```

> ⚠️ **Important** : Sans `.dockerignore`, tout le répertoire est envoyé au daemon Docker, ce qui ralentit le build.

---

## 6. Les volumes

### 6.1 Pourquoi les volumes ?

Les conteneurs sont **éphémères** : quand un conteneur est supprimé, ses données disparaissent. Les **volumes** permettent de persister les données.

### 6.2 Types de montage

| Type | Syntaxe | Usage |
|------|---------|-------|
| **Volume nommé** | `-v mon_volume:/data` | Production — géré par Docker |
| **Bind mount** | `-v /chemin/hôte:/data` | Développement — fichiers locaux |
| **tmpfs** | `--tmpfs /tmp` | Données temporaires en mémoire |

### 6.3 Commandes

```bash
# Créer un volume
docker volume create mes_donnees

# Lister les volumes
docker volume ls

# Inspecter un volume
docker volume inspect mes_donnees

# Utiliser un volume nommé
docker run -d -v mes_donnees:/app/data --name db postgres:16

# Utiliser un bind mount (développement)
docker run -d -v $(pwd)/src:/app/src --name dev mon_app:dev

# Supprimer un volume
docker volume rm mes_donnees

# Supprimer les volumes orphelins
docker volume prune
```

### 6.4 Exemple concret : PostgreSQL avec un volume

```bash
# Le volume persiste même si le conteneur est supprimé
docker run -d \
  --name postgres_db \
  -e POSTGRES_PASSWORD=secret \
  -e POSTGRES_DB=myapp \
  -v pgdata:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:16

# Vérifier que les données persistent
docker stop postgres_db
docker rm postgres_db
# Relancer avec le même volume → données toujours là
docker run -d \
  --name postgres_db \
  -e POSTGRES_PASSWORD=secret \
  -v pgdata:/var/lib/postgresql/data \
  -p 5432:5432 \
  postgres:16
```

---

## 7. Les réseaux Docker

### 7.1 Types de réseaux

| Driver | Description | Usage |
|--------|-------------|-------|
| **bridge** | Réseau par défaut, isolé | Communication entre conteneurs sur le même hôte |
| **host** | Partage le réseau de l'hôte | Performance maximale (pas d'isolation réseau) |
| **none** | Pas de réseau | Sécurité maximale |
| **overlay** | Réseau multi-hôte | Docker Swarm / clusters |

### 7.2 Commandes

```bash
# Lister les réseaux
docker network ls

# Créer un réseau
docker network create mon_reseau

# Lancer des conteneurs sur le même réseau
docker run -d --name api --network mon_reseau mon_api
docker run -d --name db --network mon_reseau postgres:16

# Inspecter un réseau
docker network inspect mon_reseau

# Connecter un conteneur à un réseau existant
docker network connect mon_reseau mon_conteneur

# Déconnecter
docker network disconnect mon_reseau mon_conteneur

# Supprimer
docker network rm mon_reseau
```

### 7.3 Résolution DNS

Sur un réseau Docker personnalisé, les conteneurs peuvent se référencer **par leur nom** :

```python
# Dans l'API, connexion à la base de données
# ✅ Utiliser le nom du conteneur comme hostname
DATABASE_URL = "postgresql://user:pass@db:5432/myapp"
#                                        ^^ nom du conteneur
```

> ⚠️ Le réseau `bridge` par défaut ne supporte **pas** la résolution DNS par nom. Toujours créer un réseau personnalisé.

---

## 8. Docker Compose — Introduction

### 8.1 Qu'est-ce que Docker Compose ?

**Docker Compose** est un outil pour définir et gérer des applications **multi-conteneurs** à l'aide d'un fichier YAML.

Au lieu de lancer N commandes `docker run`, un seul fichier `docker-compose.yml` décrit toute l'architecture.

### 8.2 Fichier docker-compose.yml minimal

```yaml
# docker-compose.yml
services:
  web:
    image: nginx:alpine
    ports:
      - "80:80"

  api:
    build: ./api
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/myapp
    depends_on:
      - db

  db:
    image: postgres:16
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: myapp
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

### 8.3 Commandes essentielles Docker Compose

```bash
# Lancer tous les services (en arrière-plan)
docker compose up -d

# Lancer et reconstruire les images
docker compose up -d --build

# Voir les logs de tous les services
docker compose logs -f

# Voir les logs d'un service spécifique
docker compose logs -f api

# Stopper tous les services
docker compose down

# Stopper et supprimer les volumes
docker compose down -v

# Lister les services actifs
docker compose ps

# Exécuter une commande dans un service
docker compose exec api bash

# Reconstruire une image spécifique
docker compose build api

# Redémarrer un service
docker compose restart api

# Voir la config résolue (après interpolation des variables)
docker compose config
```

### 8.4 Le mot-clé `depends_on`

```yaml
services:
  api:
    depends_on:
      - db       # Simple : attend que le conteneur db soit créé

  # Version avancée : attendre que le service soit healthy
  api:
    depends_on:
      db:
        condition: service_healthy

  db:
    image: postgres:16
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user"]
      interval: 5s
      timeout: 5s
      retries: 5
```

> ⚠️ `depends_on` simple ne garantit **pas** que le service est prêt, seulement qu'il est démarré. Utilisez `condition: service_healthy` pour une vraie dépendance.

---

## 9. Docker Compose — Syntaxe avancée

### 9.1 Variables d'environnement et fichier `.env`

```bash
# .env (à la racine, à côté du docker-compose.yml)
POSTGRES_USER=admin
POSTGRES_PASSWORD=supersecret
POSTGRES_DB=production_db
APP_PORT=8000
```

```yaml
# docker-compose.yml
services:
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: ${POSTGRES_DB}

  api:
    build: .
    ports:
      - "${APP_PORT}:8000"
    env_file:
      - .env          # Charge toutes les variables dans le conteneur
```

### 9.2 Profils (profiles)

Permettent de ne lancer que certains services :

```yaml
services:
  api:
    build: .
    ports:
      - "8000:8000"

  db:
    image: postgres:16

  # Seulement en développement
  adminer:
    image: adminer
    ports:
      - "8080:8080"
    profiles:
      - debug

  # Seulement pour les tests
  test-runner:
    build:
      context: .
      dockerfile: Dockerfile.test
    profiles:
      - test
```

```bash
# Lancer sans les profils (api + db uniquement)
docker compose up -d

# Lancer avec le profil debug (api + db + adminer)
docker compose --profile debug up -d

# Lancer les tests
docker compose --profile test run test-runner
```

### 9.3 Extension avec `extends` et ancres YAML

```yaml
# Ancres YAML pour éviter la répétition
x-common-env: &common-env
  TZ: Europe/Paris
  LANG: fr_FR.UTF-8

x-healthcheck-defaults: &healthcheck-defaults
  interval: 10s
  timeout: 5s
  retries: 3

services:
  api:
    build: .
    environment:
      <<: *common-env
      APP_ENV: production
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      <<: *healthcheck-defaults

  worker:
    build: .
    command: celery -A tasks worker
    environment:
      <<: *common-env
      APP_ENV: production
```

### 9.4 Override avec plusieurs fichiers

```bash
# docker-compose.yml       → config de base
# docker-compose.override.yml → surcharges dev (chargé automatiquement)
# docker-compose.prod.yml  → surcharges production

# Développement (auto : base + override)
docker compose up -d

# Production (explicite)
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

```yaml
# docker-compose.override.yml (développement)
services:
  api:
    build:
      context: .
      target: development
    volumes:
      - ./src:/app/src    # Hot reload
    environment:
      - DEBUG=true
```

```yaml
# docker-compose.prod.yml
services:
  api:
    build:
      context: .
      target: production
    restart: always
    environment:
      - DEBUG=false
    deploy:
      resources:
        limits:
          cpus: "1.0"
          memory: 512M
```

### 9.5 Réseaux personnalisés dans Compose

```yaml
services:
  api:
    networks:
      - frontend
      - backend

  db:
    networks:
      - backend   # Pas accessible depuis frontend

  nginx:
    networks:
      - frontend

networks:
  frontend:
    driver: bridge
  backend:
    driver: bridge
```

---

## 10. Multi-stage builds

### 10.1 Principe

Les **multi-stage builds** permettent d'utiliser plusieurs étapes de build pour réduire la taille finale de l'image.

### 10.2 Exemple Python

```dockerfile
# === Étape 1 : Build ===
FROM python:3.12 AS builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# === Étape 2 : Production ===
FROM python:3.12-slim AS production

# Créer un utilisateur non-root
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# Copier uniquement les dépendances installées
COPY --from=builder /install /usr/local

# Copier le code
COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 10.3 Exemple Node.js

```dockerfile
# Build
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json .
RUN npm ci --only=production

# Production
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY . .
USER node
CMD ["node", "server.js"]
```

### 10.4 Impact sur la taille

| Version | Taille |
|---------|--------|
| `python:3.12` (sans multi-stage) | ~1.0 Go |
| `python:3.12-slim` (multi-stage) | ~150 Mo |
| Avec nettoyage agressif | ~100 Mo |

---

## 11. Sécurité

### 11.1 Principes essentiels

#### ❌ Ne jamais faire

```dockerfile
# NE PAS exécuter en root
# NE PAS mettre de secrets dans le Dockerfile
ENV DB_PASSWORD=monsecret    # ❌ Visible dans l'image !

# NE PAS utiliser latest en production
FROM python:latest           # ❌ Non reproductible
```

#### ✅ Bonnes pratiques

```dockerfile
# Utiliser un tag précis
FROM python:3.12.1-slim

# Créer et utiliser un utilisateur non-root
RUN groupadd -r appuser && useradd -r -g appuser appuser
USER appuser

# Utiliser des secrets via des variables d'environnement runtime
# (passées avec docker run -e ou docker compose)
```

### 11.2 Scanner les vulnérabilités

```bash
# Scanner avec Docker Scout (intégré)
docker scout cves mon_image:1.0

# Scanner avec Trivy (outil tiers populaire)
trivy image mon_image:1.0
```

### 11.3 Rootless Docker

```bash
# Installer Docker en mode rootless (Linux)
dockerd-rootless-setuptool.sh install
```

### 11.4 Secrets Docker (Swarm / Compose)

```yaml
# docker-compose.yml
services:
  api:
    image: mon_api
    secrets:
      - db_password

secrets:
  db_password:
    file: ./secrets/db_password.txt
```

### 11.5 Lecture seule

```yaml
services:
  api:
    image: mon_api
    read_only: true           # Système de fichiers en lecture seule
    tmpfs:
      - /tmp                  # Seul /tmp est en écriture
    security_opt:
      - no-new-privileges:true
```

---

## 12. Optimisation des images

### 12.1 Choisir la bonne image de base

| Image | Taille | Usage |
|-------|--------|-------|
| `python:3.12` | ~1 Go | Développement (toutes les libs système) |
| `python:3.12-slim` | ~150 Mo | Production (libs essentielles) |
| `python:3.12-alpine` | ~50 Mo | Ultra légère (⚠️ compatibilité musl) |

> ⚠️ **Attention à Alpine** : utilise `musl libc` au lieu de `glibc`. Certaines libs Python (numpy, pandas) nécessitent une compilation plus longue ou échouent.

### 12.2 Réduire le nombre de couches

```dockerfile
# ❌ Mauvais : 3 couches
RUN apt-get update
RUN apt-get install -y curl
RUN rm -rf /var/lib/apt/lists/*

# ✅ Bon : 1 couche
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*
```

### 12.3 Ordre des instructions pour le cache

```dockerfile
# ✅ Optimal : les dépendances changent rarement
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Le code change souvent → en dernier
COPY . .
```

### 12.4 Utiliser `--no-cache-dir`

```dockerfile
# ✅ Pas de cache pip dans l'image
RUN pip install --no-cache-dir -r requirements.txt
```

---

## 13. Erreurs fréquentes et solutions

### 13.1 Erreurs de build

| Erreur | Cause | Solution |
|--------|-------|----------|
| `COPY failed: file not found` | Fichier absent du contexte de build | Vérifier le chemin + `.dockerignore` |
| `pip install échoue` | Dépendance système manquante | Ajouter `RUN apt-get install -y libpq-dev` avant pip |
| `Permission denied` | Exécution en tant que root nécessaire | Ajouter les permissions avant `USER appuser` |
| `no space left on device` | Cache Docker trop volumineux | `docker system prune -a` |

### 13.2 Erreurs au runtime

| Erreur | Cause | Solution |
|--------|-------|----------|
| `Connection refused` sur localhost | Le conteneur n'écoute pas sur 0.0.0.0 | Ajouter `--host 0.0.0.0` au serveur |
| `Connection refused` entre conteneurs | Pas sur le même réseau | Créer un réseau personnalisé ou utiliser Compose |
| `ECONNREFUSED db:5432` | Le service DB n'est pas encore prêt | Utiliser `depends_on` avec `service_healthy` |
| Port déjà utilisé | Conflit de port | Changer le port hôte : `-p 8001:8000` |

### 13.3 Erreurs Compose

| Erreur | Cause | Solution |
|--------|-------|----------|
| `service "api" depends on undefined service "database"` | Nom de service incorrect | Vérifier l'orthographe |
| `variable is not set` | Variable manquante dans `.env` | Créer le fichier `.env` ou définir la variable |
| `network not found` | Réseau externe non créé | Ajouter `external: false` ou créer le réseau |

### 13.4 Déboguer un conteneur

```bash
# Voir les logs
docker logs -f mon_conteneur

# Entrer dans le conteneur
docker exec -it mon_conteneur bash

# Si bash n'existe pas (Alpine)
docker exec -it mon_conteneur sh

# Lancer un conteneur en mode debug (remplacer CMD)
docker run -it --entrypoint bash mon_image

# Inspecter la configuration complète
docker inspect mon_conteneur

# Voir les événements Docker en temps réel
docker events
```

---

## 14. Bonnes pratiques récapitulatives

### 📋 Checklist Dockerfile

- [ ] Image de base avec tag précis (pas `latest`)
- [ ] `.dockerignore` configuré
- [ ] Instructions ordonnées pour maximiser le cache
- [ ] `--no-cache-dir` pour pip / npm ci
- [ ] Multi-stage build si possible
- [ ] Utilisateur non-root (`USER appuser`)
- [ ] `HEALTHCHECK` défini
- [ ] Couches minimisées (regrouper les `RUN`)
- [ ] Pas de secrets dans le Dockerfile
- [ ] `EXPOSE` documenté

### 📋 Checklist Docker Compose

- [ ] Fichier `.env` pour les variables sensibles
- [ ] `depends_on` avec `condition: service_healthy`
- [ ] Volumes nommés pour la persistance
- [ ] Réseaux personnalisés pour l'isolation
- [ ] `restart: unless-stopped` en production
- [ ] Limites de ressources (`deploy.resources.limits`)
- [ ] Override pour dev vs prod
- [ ] Pas de ports exposés inutilement

### 📋 Checklist Production

- [ ] Images scannées pour les vulnérabilités
- [ ] Logging centralisé configuré
- [ ] Monitoring en place (Prometheus, Grafana)
- [ ] Backups automatisés des volumes
- [ ] Stratégie de mise à jour (rolling update)
- [ ] Politique de redémarrage configurée
- [ ] Secrets gérés correctement (pas en clair)

---

> 📖 **Prochain document** : [Document 2 — Cheatsheet Docker + Compose](./02_cheatsheet_docker.md)
