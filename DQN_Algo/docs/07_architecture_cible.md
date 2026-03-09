# 🏗️ Architecture Cible Modernisée — DQN Crypto & Forex 2025

> **Objectif :** Définir l'architecture système complète pour un agent DQN de trading  
> **Stack cible :** PyTorch + Python 3.11 + FastAPI + Redis + PostgreSQL  
> **Déploiement :** Docker + Cloud (AWS/GCP) ou on-premise

---

## 1. Vue d'Ensemble — Architecture Système Complète

```mermaid
flowchart TD
    subgraph SOURCES["📡 Sources de Données"]
        A1[Exchanges\nBinance OANDA IBKR]
        A2[On-Chain\nGlassnode CryptoQuant]
        A3[News & Sentiment\nFeeds économiques]
        A4[Calendrier économique\nForexFactory]
    end
    
    subgraph INGESTION["⚙️ Data Ingestion"]
        B1[WebSocket Handler\nTemps réel]
        B2[REST API Poller\nDonnées batch]
        B3[Message Queue\nRedis Pub/Sub]
    end
    
    subgraph FEAT["🔬 Feature Pipeline"]
        C1[Feature Engineering\n50-100 indicateurs]
        C2[Normalisation\nRolling z-score]
        C3[Sequence Builder\nWindow 50-100 bars]
        C4[Market Regime\nClassification]
    end
    
    subgraph AGENTS["🧠 Agents RL"]
        D1[Agent Crypto\nTransformer DQN\nBTC ETH SOL]
        D2[Agent Forex\nLSTM DQN\nEUR GBP USD JPY]
        D3[Meta-Controller\nAllocateur capital\nPortefeuille global]
    end
    
    subgraph RISK["🛡️ Risk Management"]
        E1[Position Sizer\n1-2% par trade]
        E2[Stop-Loss ATR\nDynamique]
        E3[Portfolio Guard\nCorrelation check]
        E4[Circuit Breaker\nDD > seuil → stop]
    end
    
    subgraph EXEC["🚀 Execution Engine"]
        F1[Order Router\nMarket vs Limit]
        F2[Exchange API\nBinance OANDA REST]
        F3[Slippage Monitor]
    end
    
    subgraph MONITOR["📊 Monitoring"]
        G1[TensorBoard\nMétriques RL]
        G2[Grafana\nPerf trading live]
        G3[Alertes\nTelegram Email]
        G4[Trade Journal\nPostgreSQL]
    end
    
    SOURCES --> INGESTION --> FEAT --> AGENTS
    AGENTS --> RISK --> EXEC
    EXEC -->|feedback| INGESTION
    EXEC --> MONITOR
    AGENTS --> MONITOR
```

---

## 2. Architecture de l'Agent DQN Modernisé

### 2.1 Comparaison Architectures

```mermaid
flowchart TD
    subgraph V1["❌ Version Actuelle"]
        A[MLP simple\n1 hidden layer × 60]
        B[DQN standard\nsans PER ou DDQN]
        C[TF 0.12\nobsolète]
        D[Manual session\neta tf.Session]
    end
    
    subgraph V2["✅ Version Cible"]
        E[LSTM ou Transformer\npour séries temporelles]
        F[Rainbow DQN\nDDQN + Dueling + PER\n+ Noisy Nets]
        G[PyTorch 2.x\nEager mode GPU]
        H[Entraînement\nautomatisé + régimes]
    end
    
    style V1 fill:#3a1a1a,color:#fff
    style V2 fill:#1a3a1a,color:#fff
```

### 2.2 Architecture Rainbow DQN — Recommandée

```mermaid
flowchart TD
    subgraph INPUT["📥 Input"]
        A[Séquence temporelle\nT bougies × F features\nex: 50 bougies × 60 features]
    end
    
    subgraph ENCODER["🔄 Encodeur Temporel"]
        B[LSTM Bidirectionnel\n2 couches hidden=128]
        C[Pooling adaptatif]
        D[Sortie: vecteur 256]
    end
    
    subgraph NOISY["🎲 Noisy Networks"]
        E[NoisyLinear 256→128\nExploration paramétrique]
    end
    
    subgraph DUELING["⚡ Dueling Heads"]
        F[Value Head\n128 → 64 → 1]
        G[Advantage Head\n128 → 64 → N_actions]
        H["Q = V + A - mean(A)"]
    end
    
    subgraph DIST["📊 Distribution C51"]
        I[Q distributional\nN_atoms=51 atomes\nZmin=-10, Zmax=10]
    end
    
    A --> B --> C --> D --> E
    E --> F --> H
    E --> G --> H
    H --> I
    
    style ENCODER fill:#1a3a5c,color:#fff
    style DUELING fill:#1a4a1a,color:#fff
    style DIST fill:#4a3a1a,color:#fff
```

---

## 3. Nouveau Module `account.py` — Compte Universel

```mermaid
flowchart LR
    subgraph ACC["TradingAccount"]
        AA["+balance : float"]
        AB["+leverage : int"]
        AC["+positions : liste de Position"]
        AD["+trade_log : liste de Trade"]
        AE["+risk_pct : float = 0.02"]
        AF["+max_drawdown_pct : float = 0.15"]
        AG["+open_position direction size_pct sl tp"]
        AH["+close_position position_id : float pnl"]
        AI["+get_exposure : float pct_of_balance"]
        AJ["+is_circuit_breaker_triggered : bool"]
    end

    subgraph POS["Position"]
        PA["+id : UUID"]
        PB["+symbol : str"]
        PC["+direction : BUY ou SELL"]
        PD["+entry_price : float"]
        PE["+lot_size : float"]
        PF["+stop_loss / take_profit : float"]
        PG["+unrealized_pnl : float"]
    end

    subgraph TRD["Trade"]
        TA["+entry_price / exit_price : float"]
        TB["+direction : str"]
        TC["+pips : float"]
        TD["+pnl_net : float -- apres fees"]
        TE["+duration_bars : int"]
        TF["+fees : float -- spread+commission"]
    end

    ACC -->|"1 contient 0..*"| POS
    ACC -->|"1 contient 0..*"| TRD
```

---

## 4. Nouveau Module `environment.py` — Environnement Unifié

```mermaid
flowchart TD
    subgraph ENV["TradingEnvironment - Classe Abstraite"]
        A[reset\nNouvelle session]
        B[step action\nExécuter action env]
        C[observation\nFeature vector normalisé]
        D[reward\nP&L + frais + Sharpe]
        E[done\nFin session ou drawdown max]
        F[info\nMétriques détaillées]
    end
    
    subgraph CRYPTO_ENV["CryptoEnvironment"]
        G[24/7 continu]
        H[Funding rate inclus]
        I[Volume on-chain features]
        J[Liquidation watchdog]
    end
    
    subgraph FOREX_ENV["ForexEnvironment"]
        K[Sessions Asie London NY]
        L[News event filter]
        M[Spread bid-ask simulé]
        N[Rollover overnight]
    end
    
    ENV --> CRYPTO_ENV
    ENV --> FOREX_ENV
```

---

## 5. Nouveau Module `risk_manager.py`

```python
class RiskManager:
    """
    Gestionnaire de risque centralisé — absent des deux projets actuels
    Responsabilité: valider chaque décision de l'agent avant exécution
    """
    
    def __init__(self, config):
        self.max_risk_per_trade = config['max_risk_pct']  # 0.02 = 2%
        self.max_daily_drawdown = config['max_daily_dd']  # 0.05 = 5%
        self.max_correlation_exposure = 0.8
        
    def validate_trade(self, proposed_trade, portfolio_state, market_state):
        """
        Chaîne de validation avant chaque trade.
        Retourne (is_valid, rejection_reason, adjusted_trade)
        """
        checks = [
            self._check_balance_sufficient(proposed_trade, portfolio_state),
            self._check_daily_drawdown(portfolio_state),
            self._check_correlation_exposure(proposed_trade, portfolio_state),
            self._check_news_filter(market_state),
            self._check_session_viability(market_state),
            self._check_spread_cost(market_state),
        ]
        
        for is_ok, reason in checks:
            if not is_ok:
                return False, reason, None
        
        # Ajuster la taille si nécessaire
        adjusted_trade = self._adjust_position_size(proposed_trade, portfolio_state)
        return True, None, adjusted_trade
    
    def _check_daily_drawdown(self, portfolio_state):
        daily_dd = portfolio_state['daily_drawdown']
        if daily_dd > self.max_daily_drawdown:
            return False, f"Circuit breaker: drawdown journalier {daily_dd:.1%} > {self.max_daily_drawdown:.1%}"
        return True, None
    
    def _adjust_position_size(self, trade, portfolio_state):
        """Kelly Criterion simplifié ou risque fixe"""
        available_risk = self.max_risk_per_trade * portfolio_state['balance']
        atr = portfolio_state['current_atr']
        pip_value = portfolio_state['pip_value']
        
        # SL = 1.5 × ATR en pips
        sl_pips = (atr * 1.5) / 0.0001
        
        # Taille basée sur risque
        lot_size = available_risk / (sl_pips * pip_value)
        return {**trade, 'lot_size': min(lot_size, trade.get('max_lot', lot_size))}
```

---

## 6. Pipeline d'Entraînement Modernisé

```mermaid
flowchart TD
    START([Début entraînement]) --> DATA[Chargement données\nHistorique 2-5 ans]
    DATA --> FEAT[Feature Engineering\nNormalisation]
    FEAT --> REGIME[Détection régimes\nBull Bear Sideway]
    REGIME --> SPLIT[Walk-Forward Split\nN fenêtres glissantes]
    
    SPLIT --> TRAIN_LOOP{Fenêtre courante}
    TRAIN_LOOP --> ENV_INIT[Initialiser environnement\nPériode train]
    ENV_INIT --> EPISODE_LOOP{Episode < max_episodes}
    
    EPISODE_LOOP --> STEP[Exécuter step\nobs → action → reward]
    STEP --> PER[Stocker dans PER Buffer\navec priorité TD-error]
    PER --> LEARN{Step % train_freq?}
    LEARN -->|oui| BATCH[Sampler batch PER\n32 transitions]
    BATCH --> DDQN[DDQN update\neval net]
    DDQN --> TARGET{Step % target_freq?}
    TARGET -->|oui| COPY[Copier poids\neval → target]
    TARGET -->|non| EPISODE_LOOP
    COPY --> EPISODE_LOOP
    
    EPISODE_LOOP -->|terminé| EVAL[Évaluation sur val set]
    EVAL --> LOG[Logger métriques\nTensorBoard Grafana]
    LOG --> TRAIN_LOOP
    
    TRAIN_LOOP -->|Dernière fenêtre| FINAL[Rapport final\nSharpe Drawdown Win-Rate]
```

---

## 7. Stack Technique Cible

### Dépendances Python

```toml
# pyproject.toml
[project]
name = "dqn-trading"
version = "2.0.0"
requires-python = ">=3.11"

dependencies = [
    # ML Core
    "torch>=2.2.0",
    "torchvision>=0.17.0",
    "numpy>=1.26.0",
    "scipy>=1.12.0",
    
    # Data
    "pandas>=2.2.0",
    "polars>=0.20.0",    # Pour manipulation rapide
    "ta>=0.11.0",        # Technical analysis
    "ccxt>=4.2.0",       # Crypto exchanges API
    "oandapyV20>=0.7.0", # OANDA API Forex
    
    # Infrastructure
    "redis>=5.0.0",
    "sqlalchemy>=2.0.0",
    "psycopg2-binary>=2.9.0",
    "fastapi>=0.110.0",
    
    # Monitoring
    "tensorboard>=2.16.0",
    "wandb>=0.16.0",
    "prometheus-client>=0.20.0",
    
    # Utils
    "pydantic>=2.6.0",
    "loguru>=0.7.0",
    "hydra-core>=1.3.0",  # Configuration management
]
```

### Structure Projet Cible

```
dqn-trading-v2/
├── config/
│   ├── crypto_btc.yaml
│   ├── forex_eurusd.yaml
│   └── base.yaml
├── src/
│   ├── agents/
│   │   ├── rainbow_dqn.py      ← Agent principal
│   │   ├── networks.py          ← LSTM / Transformer / MLP
│   │   └── per_buffer.py        ← Prioritized Replay
│   ├── environments/
│   │   ├── base_env.py
│   │   ├── crypto_env.py
│   │   └── forex_env.py
│   ├── features/
│   │   ├── technical.py         ← RSI MACD ATR etc.
│   │   ├── normalizer.py
│   │   └── regime_detector.py
│   ├── risk/
│   │   ├── risk_manager.py
│   │   ├── position_sizer.py
│   │   └── portfolio.py
│   ├── data/
│   │   ├── binance_loader.py
│   │   ├── oanda_loader.py
│   │   └── cache.py             ← Redis cache
│   ├── execution/
│   │   ├── order_router.py
│   │   └── live_trader.py
│   └── monitoring/
│       ├── metrics.py
│       └── alerting.py
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_backtest_analysis.ipynb
│   └── 03_regime_analysis.ipynb
├── tests/
│   ├── test_agent.py
│   ├── test_environment.py
│   └── test_risk_manager.py
├── docker-compose.yml
└── Dockerfile
```

---

## 8. Métriques de Succès du Projet

| Phase | Critère | Mesure |
|---|---|---|
| **Backtesting** | Sharpe > 1.0 sur 2 ans | Out-of-sample |
| **Paper Trading 3 mois** | Sharpe > 0.8 sans reparamétrisation | Live data |
| **Live Small Size** | Max Drawdown < 10% | Capital réel |
| **Production** | Sharpe > 1.2 annualisé | Capital réel 6 mois |

---

> 💡 **Approche recommandée :** Commencer par le Forex-DQN (plus proche du live trading) en appliquant les corrections de Niveau 1, puis itérer vers le Niveau 3 basé sur les résultats de backtesting.
