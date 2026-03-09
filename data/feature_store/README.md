# 🗄️ Feature Store & Data Persistence
> **Module de Référence** : `data/feature_store`

## 1. Concept : La Source Unique de Vérité

Le Feature Store est la colonne vertébrale du système. Il découple les producteurs de données (Agents) des consommateurs (Orchestrateur, IA).
Au lieu de passer des objets Python en mémoire, tout passe par ce stockage structuré.

### Avantages
*   **Time-Travel** : On peut relire l'état exact du marché tel qu'il était il y a 3 mois à 14h00.
*   **Débogage** : Si l'orchestrateur prend une mauvaise décision, on peut inspecter les données qu'il a lues dans la base à ce moment précis.
*   **Partage** : Plusieurs agents peuvent lire les mêmes données sans recalculer.

---

## 2. Schéma de Base de Données (SQL)

Nous utilisons un modèle relationnel optimisé pour les séries temporelles.

### Table Principale : `market_features`

```sql
CREATE TABLE market_features (
    timestamp       TIMESTAMPTZ NOT NULL,
    asset           VARCHAR(10) NOT NULL,
    timeframe       VARCHAR(5) NOT NULL,
    
    -- Données Brutes (faculpatif si stocké ailleurs)
    open            DOUBLE PRECISION,
    close           DOUBLE PRECISION,
    
    -- Features Techniques (JSONB pour flexibilité)
    features        JSONB, 
    -- Ex: {"sma_20": 1.12, "rsi": 55.4}
    
    -- États / Signaux (JSONB)
    signals         JSONB,
    -- Ex: {"trend": "bullish", "cross": "golden"}
    
    -- Métadonnées
    created_at      TIMESTAMPTZ DEFAULT NOW(),
    quality_score   FLOAT,
    
    PRIMARY KEY (timestamp, asset, timeframe)
);

-- Transformation en Hypertable (TimescaleDB) pour perf
SELECT create_hypertable('market_features', 'timestamp');
```

---

## 3. Stockage Parquet (Archives & Backtest)

Pour les très gros volumes d'historique (ex: 10 ans de M1 sur 50 actifs), la base SQL peut devenir lente.
Le système inclut un module d'archivage qui déplace les vieilles données (> 3 mois) vers des fichiers **Parquet** compressés.

Structure de dossier :
`data/feature_store/parquet/BTCUSD/H1/2023.parquet`

Cela permet de charger des années de données en quelques secondes pour le Backtesting via Pandas, sans surcharger la DB de production.
