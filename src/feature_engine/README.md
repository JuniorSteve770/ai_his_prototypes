# ⚙️ Feature Engine & Technical Agents
> **Module de Référence** : `src/feature_engine` & `src/agents_technical`

## 1. Vue d'Ensemble

Le Feature Engine est l'usine de traitement du système. Il orchestre les agents techniques qui transforment des données brutes (prix) en informations exploitables (indicateurs, setups).

### 🛑 Responsabilités
*   **CE QU'IL FAIT** :
    *   Récupère l'historique nécessaire depuis le Feature Store.
    *   Exécute les agents techniques en parallèle.
    *   Garantit que les indicateurs sont calculés de manière identique en Backtest et en Live.
    *   Évalue la "Santé" des features (Feature Health).
*   **CE QU'IL NE FAIT PAS** :
    *   Ne prend aucune décision de trading (Achat/Vente).
    *   Oublie tout état précédent (Stateless) : à chaque exécution, il recalcule sur la base des données fournies.

---

## 2. Architecture des Agents Techniques (`src/agents_technical`)

Chaque agent est un module indépendant respectant une interface stricte.

### Interface Standard (`BaseAgent`)

```python
class BaseAgent:
    def compute(self, candles: DataFrame, params: dict) -> AgentResult:
        """
        Input: Dataframe OHLCV standardisé
        Output: Objet contenant 'features', 'signals', 'metadata'
        """
        pass
```

### Catalogue des Agents

1.  **SMA Agent (`sma_agent.py`)** -> *Suivi de Tendance*
    *   Compare M15, H1, H4.
    *   Outputs : `trend_h4` (bull/bear), `distance_to_ma` (volatilité), `golden_cross` (bool).
2.  **RSI/Stoch Agent (`oscillator_agent.py`)** -> *Retour à la moyenne*
    *   Outputs : `overbought` (>70/80), `divergence` (prix monte mais oscillateur descend).
3.  **Macd Agent (`macd_agent.py`)** -> *Momentum*
    *   Outputs : `histogram_slope` (accélération), `zero_cross`.
4.  **Price Action Agent (`candle_pattern.py`)** -> *Signal Immédiat*
    *   Détection pure de chandeliers japonais (Pinbar, Engulfing).

---

## 3. Feature Health & Quality Gates

Avant d'être envoyée à l'orchestrateur, chaque feature est auditée.

### Métriques de Santé (Health Metrics)
Chaque calcul retourne un score de qualité :
*   **`sample_size_ok`** : A-t-on eu assez de bougies pour calculer la Moyenne Mobile 200 ? (Si on a que 50 bougies -> `False`).
*   **`freshness`** : Le calcul est-il basé sur la dernière bougie close ?
*   **`volatility_stability`** : Les données sont-elles suffisamment stables pour être fiables ?

**Règle d'Or** : Si `health_score < 100%`, la feature est marquée `UNRELIABLE` et l'orchestrateur l'ignorera.

---

## 4. Flux de Données Interne

```mermaid
graph LR
    DB[(Feature Store)] -->|Fetch 500 Candles| Loader[DataLoader]
    Loader -->|Distribute| Agent1[SMA Agent]
    Loader -->|Distribute| Agent2[RSI Agent]
    Agent1 -->|Dict Result| Agg[Aggregator]
    Agent2 -->|Dict Result| Agg
    Agg -->|Quality Check| Gate[Quality Gate]
    Gate -->|Valid Features| Output[Feature Store / Cache]
```

---

## 5. Configuration via Fichiers

Pas de paramètres "en dur" dans le code. Tout est dans `configs/strategies/indicators.yaml`.

```yaml
sma_agent:
  fast_period: 20
  slow_period: 50
  timeframes: ["M15", "H1", "H4"]

rsi_agent:
  period: 14
  overbought_level: 70
```

Cela permet de changer les réglages sans redéployer le code Docker.
