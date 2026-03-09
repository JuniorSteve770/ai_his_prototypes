# Spécifications Techniques Détaillées
> **Système de Trading Algorithmique Multi-Agents**

Ce document détaille l'architecture technique, les schémas de données, et les configurations d'infrastructure pour le système. Il sert de **référence d'implémentation** pour les développeurs.

---

## 1. Architecture du Système

Le système utilise une architecture **Micro-Services** orchestrée par Docker, favorisant le découplage et la résilience.

### 1.1 Diagramme des Conteneurs (Logique)

```mermaid
graph TD
    Data[Data Feed / Broker] -->|OHLCV| Ingest[Ingestion Service]
    Ingest -->|Raw Data| DB[(Feature Store DB)]
    
    subgraph "Feature Engine Container"
        SMA[SMA Agent]
        MACD[MACD Agent]
        Candle[Price Action Agent]
    end
    
    subgraph "Risk Engine Container"
        Vol[Volatility Calc]
        Corr[Correlation Matrix]
    end
    
    DB -->|Read History| SMA
    DB -->|Read History| MACD
    DB -->|Read History| Candle
    DB -->|Read History| Vol
    
    SMA -->|Write Features| DB
    MACD -->|Write Features| DB
    Candle -->|Write Features| DB
    Vol -->|Write Risks| DB
    
    DB -->|Stream Features| Orch[Orchestrator]
    Orch -->|Consult| Policy[Policy Agent AI]
    Orch -->|Verify| Memory[Backtesting Engine]
    Policy -->|Validate| Orch
    Memory -->|Pattern Match| Orch
    Orch -->|Send Order| Exec[Execution Gateway]
    Exec -->|API| Broker[Market Broker]
```

---

## 2. Contrat de Données (Feature Store)

Le cœur du système est la base de données qui agit comme un bus de communication asynchrone. Nous privilégions **PostgreSQL** avec l'extension **TimescaleDB** (optionnelle mais recommandée) pour les séries temporelles.

### 2.1 Schéma de la Table `market_features`

Cette table stocke les outputs normalisés de tous les agents.

| Colonne | Type | Description | Exemple |
| :--- | :--- | :--- | :--- |
| `timestamp` | `TIMESTAMPTZ` | Clé primaire (Temps) | `2023-10-27 14:00:00+00` |
| `asset` | `VARCHAR(10)` | Clé primaire (Actif) | `EURUSD`, `BTCUSD` |
| `timeframe` | `VARCHAR(5)` | Clé primaire (Unité de temps) | `H1`, `M15` |
| `agent_id` | `VARCHAR(20)` | Source de la donnée | `sma_agent`, `macd_agent` |
| `features` | `JSONB` | Valeurs numériques calculées | `{"slope": 0.001, "value": 1.05}` |
| `states` | `JSONB` | États catégoriels | `{"trend": "bullish", "cross": "golden"}` |
| `quality` | `JSONB` | Métadonnées de qualité | `{"gap": false, "latency_ms": 12}` |
| `created_at` | `TIMESTAMPTZ` | Heure d'insertion système | `2023-10-27 14:00:01+00` |

### 2.2 Exemple de Payload JSON (Sortie d'Agent)

Structure standard que tout agent DOIT retourner :

```json
{
  "meta": {
    "asset": "XAUUSD",
    "timeframe": "H4",
    "timestamp": "2023-10-27T14:00:00Z",
    "agent": "macd_core"
  },
  "data": {
    "macd_line": 12.45,
    "signal_line": 10.20,
    "histogram": 2.25
  },
  "state": {
    "regime": "bullish_expansion",
    "crossover": "false",
    "zero_cross": "true"
  },
  "health": {
    "input_rows_used": 200,
    "status": "ok"
  }
}
```

---

## 3. Définition des Services (Docker)

Architecture Docker Compose pour le déploiement.

### 3.1 Structure du Projet (Fichiers)

```text
/project_root
├── docker-compose.yml
├── .env
├── /data                # Volumes persistants
├── /src
│   ├── /agents          # Logique métier des indicateurs
│   ├── /core            # Classes de base et connecteurs DB
│   ├── /orchestrator    # Logique de décision
│   ├── /backtesting     # Mémoire de marché et Replay
│   └── /execution       # Connecteurs Broker
└── /services            # Entrypoints Docker
    ├── /feature_engine  # Dockerfile pour les agents
    ├── /orchestrator    # Dockerfile pour le cerveau
    └── /risk_engine     # Dockerfile pour le risque
```

### 3.2 Configuration `docker-compose.yml`

```yaml
version: '3.9'

services:
  # Base de données centrale
  db:
    image: postgres:15-alpine
    container_name: trading_db
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASS}
      POSTGRES_DB: feature_store
    volumes:
      - pg_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    networks:
      - trade_net
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER}"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Moteur de calcul des indicateurs (Scalable)
  feature_engine:
    build: 
      context: .
      dockerfile: ./services/feature_engine/Dockerfile
    container_name: feature_engine
    restart: on-failure
    depends_on:
      db:
        condition: service_healthy
    environment:
      - DB_HOST=db
      - WORKER_MODE=calc
    networks:
      - trade_net

  # Orchestrateur (Décisionneur)
  orchestrator:
    build: 
      context: .
      dockerfile: ./services/orchestrator/Dockerfile
    container_name: orchestrator
    restart: unless-stopped
    depends_on:
      - feature_engine
    environment:
      - RISK_LIMIT_DAILY=2.0
      - AI_ENABLED=true
    networks:
      - trade_net

  # Backtesting Engine (Mémoire de Marché)
  backtesting:
    build: 
      context: .
      dockerfile: ./services/backtesting/Dockerfile
    container_name: backtesting_engine
    restart: unless-stopped
    environment:
      - MEMORY_MODE=live_verification
    networks:
      - trade_net

networks:
  trade_net:
    driver: bridge

volumes:
  pg_data:
```

---

## 4. Logique de l'Orchestrateur

L'orchestrateur ne fait pas de calcul technique, il fait de la **fusion de capteurs**.

### 4.1 Algorithme de Décision (Pseudo-code)

```python
def make_decision(asset, current_features):
    # 1. Calcul du Score Technique (0-100)
    score = 0
    weights = {"H4": 0.5, "H1": 0.3, "M15": 0.2}
    
    for tf, weight in weights.items():
        tf_data = current_features.get(tf)
        if tf_data.sma_trend == "bullish": score += 20 * weight
        if tf_data.macd_momentum > 0: score += 15 * weight
        if tf_data.stoch_zone == "oversold": score += 15 * weight

    # 2. Vérification du Risque (Gatekeeper)
    risk_check = risk_engine.check(asset)
    if not risk_check.allowed:
        return Decision(action="WAIT", reason=risk_check.reason)

    # 3. Validation Mémoire (Backtesting Engine)
    memory_check = backtesting_engine.validate(current_features)
    if memory_check.status == "NO_MATCH":
        return Decision(action="WAIT", reason="Pattern non reconnu historiquement")

    # 4. Consultation IA (Gouvernance)
    if score > 75:
        ai_opinion = policy_agent.review(asset, score, context=current_features)
        if ai_opinion.approval == "REJECT":
            return Decision(action="WAIT", reason=f"AI Veto: {ai_opinion.comment}")
            
        return Decision(
            action="BUY", 
            size=risk_calc.get_size(asset), 
            reason=f"Score {score} + AI Validation"
        )
        
    return Decision(action="WAIT", reason="Score insufficient")
```

---

## 5. Rôle de l'IA (Policy Agent)

L'IA n'est pas utilisée pour calculer une moyenne mobile (ce qui serait lent et inexact), mais pour **contextualiser**.

**Prompt Système suggéré :**
> "Tu es un Gestionnaire de Risque Senior. On te présente un scénario de trade potentiel sur XAUUSD.
> Le système technique donne un signal d'achat fort (Score 85/100).
> Cependant, la volatilité récente est de 250% par rapport à la moyenne.
> Analyse la cohérence entre le signal technique de tendance (SMA) et le régime de volatilité (ATR).
> Si le risque est trop élevé pour une stratégie de suivi de tendance, oppose ton VETO.
> Sinon, valide le trade et résume les raisons en une phrase pour le journal de trading."

---

## 6. Bonnes Pratiques de Développement

1.  **Typage Strict** : Utiliser `Pydantic` pour tous les échanges de données entre agents.
2.  **Logs Structurés** : Pas de `print()`. Utiliser un logger JSON pour pouvoir debugger dans Docker.
3.  **Idempotence** : Si un agent redémarre, il ne doit pas renvoyer 2 fois le même ordre.
4.  **Timezone** : Tout est en UTC. Toujours. Pas d'exception.
