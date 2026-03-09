# 📋 Document 2 — Cheatsheet Docker + Docker Compose

> Fiche ultra-synthèse — à garder sous la main

---

## 🐳 Docker — Images

| Commande | Description |
|----------|-------------|
| `docker build -t nom:tag .` | Construire une image |
| `docker build -f Dockerfile.prod -t nom:prod .` | Build avec Dockerfile spécifique |
| `docker images` | Lister les images |
| `docker pull image:tag` | Télécharger une image |
| `docker push registry/image:tag` | Pousser vers un registre |
| `docker tag image:old image:new` | Re-taguer une image |
| `docker rmi image:tag` | Supprimer une image |
| `docker image prune -a` | Supprimer images inutilisées |
| `docker history image:tag` | Historique des couches |
| `docker inspect image:tag` | Détails de l'image |
| `docker save -o fichier.tar image:tag` | Exporter en tarball |
| `docker load -i fichier.tar` | Importer depuis tarball |

---

## 📦 Docker — Conteneurs

| Commande | Description |
|----------|-------------|
| `docker run -d --name c nom:tag` | Lancer un conteneur détaché |
| `docker run -it nom:tag bash` | Lancer en mode interactif |
| `docker run -p 8080:80 nom:tag` | Exposer un port (hôte:conteneur) |
| `docker run -e VAR=val nom:tag` | Passer une variable d'env |
| `docker run -v vol:/data nom:tag` | Monter un volume |
| `docker run --rm nom:tag` | Supprimer après arrêt |
| `docker run --network net nom:tag` | Connecter à un réseau |
| `docker ps` | Conteneurs actifs |
| `docker ps -a` | Tous les conteneurs |
| `docker stop c` | Arrêter |
| `docker start c` | Démarrer |
| `docker restart c` | Redémarrer |
| `docker rm c` | Supprimer |
| `docker rm -f c` | Forcer la suppression |
| `docker logs c` | Voir les logs |
| `docker logs -f c` | Suivre les logs en temps réel |
| `docker logs --tail 50 c` | 50 dernières lignes |
| `docker exec -it c bash` | Ouvrir un shell |
| `docker exec c commande` | Exécuter une commande |
| `docker cp c:/chemin ./local` | Copier depuis le conteneur |
| `docker cp ./local c:/chemin` | Copier vers le conteneur |
| `docker stats` | Stats CPU/RAM/réseau |
| `docker top c` | Processus internes |
| `docker inspect c` | Détails complets |

---

## 💾 Docker — Volumes

| Commande | Description |
|----------|-------------|
| `docker volume create nom` | Créer un volume |
| `docker volume ls` | Lister |
| `docker volume inspect nom` | Détails |
| `docker volume rm nom` | Supprimer |
| `docker volume prune` | Supprimer les orphelins |

**Syntaxe de montage :**
```
-v volume_nomme:/chemin/conteneur      # Volume nommé (prod)
-v /chemin/hote:/chemin/conteneur      # Bind mount (dev)
-v /chemin/hote:/chemin/conteneur:ro   # Lecture seule
```

---

## 🌐 Docker — Réseaux

| Commande | Description |
|----------|-------------|
| `docker network create nom` | Créer un réseau |
| `docker network ls` | Lister |
| `docker network inspect nom` | Détails |
| `docker network connect nom c` | Connecter un conteneur |
| `docker network disconnect nom c` | Déconnecter |
| `docker network rm nom` | Supprimer |
| `docker network prune` | Supprimer inutilisés |

---

## 🧹 Docker — Nettoyage

| Commande | Description |
|----------|-------------|
| `docker system prune` | Nettoyage léger |
| `docker system prune -a` | Nettoyage complet (tout) |
| `docker system prune -a --volumes` | Nettoyage + volumes |
| `docker system df` | Espace disque utilisé |

---

## 📝 Dockerfile — Instructions

```dockerfile
FROM image:tag              # Image de base
WORKDIR /app                # Répertoire de travail
COPY src dest               # Copier fichiers
ADD src dest                # Copier + décompresser
RUN commande                # Exécuter pendant le build
CMD ["cmd", "arg"]          # Commande par défaut
ENTRYPOINT ["cmd"]          # Point d'entrée fixe
ENV CLE=valeur              # Variable d'environnement
ARG CLE=valeur              # Variable de build
EXPOSE 8000                 # Documenter le port
VOLUME /data                # Point de montage
USER appuser                # Changer d'utilisateur
LABEL key="value"           # Métadonnées
HEALTHCHECK CMD curl ...    # Vérification santé
```

---

## 🐙 Docker Compose — Commandes

| Commande | Description |
|----------|-------------|
| `docker compose up -d` | Lancer tout en arrière-plan |
| `docker compose up -d --build` | Lancer + reconstruire |
| `docker compose down` | Arrêter tout |
| `docker compose down -v` | Arrêter + supprimer volumes |
| `docker compose ps` | État des services |
| `docker compose logs -f` | Logs en temps réel |
| `docker compose logs -f api` | Logs d'un service |
| `docker compose exec api bash` | Shell dans un service |
| `docker compose build` | Reconstruire les images |
| `docker compose build api` | Reconstruire un service |
| `docker compose restart api` | Redémarrer un service |
| `docker compose pull` | Mettre à jour les images |
| `docker compose config` | Valider la config |
| `docker compose run api pytest` | Lancer une commande one-shot |
| `docker compose --profile debug up -d` | Lancer avec profil |
| `docker compose -f f1.yml -f f2.yml up` | Multi-fichiers |

---

## 🐙 Docker Compose — Syntaxe YAML

```yaml
services:
  nom_service:
    image: image:tag                    # Ou build: ./chemin
    build:
      context: .
      dockerfile: Dockerfile.prod
      target: production               # Multi-stage
    ports:
      - "8080:80"                       # hôte:conteneur
    environment:
      VAR: valeur
    env_file:
      - .env
    volumes:
      - nom_volume:/chemin
      - ./local:/chemin                 # Bind mount
    networks:
      - mon_reseau
    depends_on:
      db:
        condition: service_healthy
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost/health"]
      interval: 10s
      timeout: 5s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: "0.5"
          memory: 256M
    profiles:
      - debug

volumes:
  nom_volume:

networks:
  mon_reseau:
    driver: bridge
```

---

## 🔑 Aide-mémoire rapide

```
docker run = créer + lancer un conteneur
docker exec = exécuter dans un conteneur existant
docker build = construire une image
docker compose up = lancer un stack
docker compose down = arrêter un stack

-d = détaché (arrière-plan)
-it = interactif + terminal
-p = port
-v = volume
-e = variable d'environnement
--name = nommer le conteneur
--rm = supprimer après arrêt
--build = reconstruire avant de lancer
-f = fichier spécifique
```

---

> 📖 **Prochain document** : [Document 3 — Projet 1 guidé](./03_projet1_fastapi_postgres.md)
