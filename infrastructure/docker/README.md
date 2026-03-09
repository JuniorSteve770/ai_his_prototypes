# 🏗️ Docker Infrastructure & Deployment
> **Module de Référence** : `infrastructure/docker`

## 1. Vue d'Ensemble

Ce dossier contient toute l'IaC (Infrastructure as Code) nécessaire pour déployer le système de manière reproductible, que ce soit sur un PC portable de développeur ou un serveur de production VPS.

---

## 2. Architecture Docker Compose

Le système est composé de plusieurs services interagissant via un réseau privé Docker.

### Services (Conteneurs)

| Service | Image Base | Rôle | Dépendances |
| :--- | :--- | :--- | :--- |
| **`postgres_db`** | `postgres:15` | Stockage persistant (Feature Store) | - |
| **`redis_cache`** | `redis:alpine` | Cache volatilité & Pub/Sub | - |
| **`ingestion`** | `python:3.10` | Connecteurs Broker -> DB | DB |
| **`feature_engine`** | `python:3.10` | Calculs techniques (Scalable) | DB, Redis |
| **`risk_engine`** | `python:3.10` | Validation Risque & Matrices | DB |
| **`orchestrator`** | `python:3.10` | Cerveau décisionnel | Feature, Risk |
| **`execution`** | `python:3.10` | Passerelle Broker | Orchestrator |

### Réseaux (Networks)
*   **`trade_network` (internal)** : Réseau bridge isolé. Aucun port n'est exposé vers internet, sauf ceux explicitement mappés (ex: Port DB pour admin).

---

## 3. Gestion des Données (Volumes)

La persistance est critique.
*   `pg_data` : Volume Docker géré pour la base de données. Ne jamais perdre ce volume sous peine de perdre tout l'historique et le journal des trades.
*   `logs_volume` : Volume partagé monté sur `/var/logs` dans tous les conteneurs pour centraliser les fichiers de log.

---

## 4. Sécurité & Secrets

Aucun mot de passe n'est hardcodé dans `docker-compose.yml`.
Nous utilisons des fichiers **`.env`** (non versionnés dans Git) :

```bash
# .env example
POSTGRES_PASSWORD=SecretPassword123!
BROKER_API_KEY=xxyyzz
OPENAI_API_KEY=sk-...
```

En production, ces secrets peuvent être injectés via Docker Swarm Secrets ou un Vault externe.

---

## 5. Commandes Utiles

**Démarrer la stack complète (Mode Détaché)** :
```bash
docker-compose up -d
```

**Voir les logs d'un service spécifique (ex: Orchestrator)** :
```bash
docker-compose logs -f orchestrator
```

**Reconstruire après modification de code** :
```bash
docker-compose up -d --build
```
