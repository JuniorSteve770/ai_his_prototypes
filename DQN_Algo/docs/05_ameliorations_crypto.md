# 🪙 Plan d'Amélioration — Application au Marché Crypto

> **Marchés ciblés :** Bitcoin, Ethereum, Altcoins (Binance, Coinbase, Bybit)  
> **Horizons :** Scalping (1-15 min), Intraday (1h-4h), Swing Trading (1j-1sem)  
> **Base :** Amélioration des projets DQN existants

---

## 1. Contexte Marché Crypto 2025-2026

### Caractéristiques Uniques du Marché Crypto

```mermaid
flowchart TD
    ROOT([Marché Crypto 2025])
    ROOT --> OPP[Opportunités]
    ROOT --> DEF[Défis]
    ROOT --> TEND[Tendances 2025]

    OPP --> O1[Volatilité élevée 3-10x Forex]
    OPP --> O2[24h/7 sans interruption]
    OPP --> O3[Liquidité croissante]
    OPP --> O4[Données publiques on-chain]
    OPP --> O5[Perpétuels avec funding rate]

    DEF --> D1[Manipulation whale]
    DEF --> D2[Flash crashes]
    DEF --> D3[Régulation incertaine]
    DEF --> D4[Frais funding rate élevés]
    DEF --> D5[Corrélations non linéaires]

    TEND --> T1[BTC ETF spot approuvé]
    TEND --> T2[Institutionnels arrivée massive]
    TEND --> T3[Layer 2 maturité]
    TEND --> T4[DeFi intégration croissante]
```

### Métriques de Marché Clés

| Métrique                    | BTC/USD         | ETH/USD          | Altcoins        |
| --------------------------- | --------------- | ---------------- | --------------- |
| Volatilité journalière moy. | 3-8%            | 4-10%            | 5-20%           |
| Volume journalier           | ~20B$           | ~10B$            | Variable        |
| Spread moyen Binance        | 0.01%           | 0.01%            | 0.02-0.1%       |
| Funding rate perp           | ±0.01-0.1% / 8h | ±0.01-0.15% / 8h | ±0.01-0.5% / 8h |
| Horaires trading            | 24/7            | 24/7             | 24/7            |

---

## 2. Plan d'Amélioration — Architecture DQN Crypto

### 2.1 Vue d'Ensemble des Améliorations

```mermaid
flowchart TD
    subgraph BASE["📦 Base Actuelle"]
        A[DQN Simple\n1 couche cachée\nOHLC 2 semaines\nPas de frais]
    end

    subgraph L1["🟢 Niveau 1 — Quick Wins 2-4 semaines"]
        B[Migration PyTorch\nou TF2 Keras]
        C[Données 2+ ans\nvia CCXT/Binance API]
        D[Normalisation\nz-score ou min-max]
        E[Frais simulés\n0.1% maker/taker]
        F[Stop-Loss basique\n2-5% fixe]
    end

    subgraph L2["🟡 Niveau 2 — Améliorations 1-3 mois"]
        G[Features techniques\nRSI MACD ATR BB]
        H[Reward engineering\nSharpe-like reward]
        I[DDQN + Dueling\n+ Prioritized Replay]
        J[Multi-asset\nBTC ETH SOL sur 1 agent]
        K[Walk-forward validation]
    end

    subgraph L3["🔴 Niveau 3 — Architecture Expert 3-12 mois"]
        L[Architecture Transformer\nSelf-Attention sur séries temp]
        M[On-chain features\nWhale detection]
        N[Régimes de marché\nclassification bull/bear/sideway]
        O[Live trading\nBinance API WebSocket]
        P[Risk parity\ngestion portefeuille multi-assets]
    end

    BASE --> L1 --> L2 --> L3

    style BASE fill:#3a1a1a,color:#fff
    style L1 fill:#1a3a1a,color:#fff
    style L2 fill:#1a2a4a,color:#fff
    style L3 fill:#4a1a4a,color:#fff
```

---

## 3. Niveau 1 — Quick Wins (2-4 Semaines)

### 3.1 Migration du Code vers PyTorch

**Avant (TF 0.12) :**

```python
# ❌ Code actuel — ne fonctionne plus
sess = tf.Session()
s = tf.placeholder(tf.float32, [None, n_features])
q_eval = tf.layers.dense(s, 60, activation=tf.nn.relu)
```

**Après (PyTorch moderne) :**

```python
# ✅ Version moderne
import torch
import torch.nn as nn

class DQNNetwork(nn.Module):
    def __init__(self, n_features, n_actions, hidden_dim=64):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_features, hidden_dim),
            nn.LayerNorm(hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Linear(hidden_dim // 2, n_actions)
        )

    def forward(self, x):
        return self.net(x)
```

### 3.2 Collecte de Données via CCXT

```python
# Collecte de données OHLCV via API publique
import ccxt
import pandas as pd

exchange = ccxt.binance()

def fetch_ohlcv(symbol, timeframe='5m', since_days=365*2):
    since = exchange.parse8601(f'{since_days}d')
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe, since=since)
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    return df

# Données disponibles: BTC/USDT, ETH/USDT, SOL/USDT, etc.
btc_data = fetch_ohlcv('BTC/USDT', '5m')  # 2 ans de données 5min
```

### 3.3 Normalisation des Prix

```mermaid
flowchart LR
    A[Prix bruts\nBTC: 42,000-68,000\nETH: 2,000-4,000] --> B[Problème\nAmplitudes très différentes]
    B --> C{Méthode?}
    C -->|Option 1| D[Z-score\nn = x-mean/std\npar fenêtre glissante]
    C -->|Option 2| E[Rendements log\nr = log Pt/Pt-1]
    C -->|Option 3| F[Min-Max rolling\nx = x-min/max-min]
    D --> G[✅ Recommandé\npour DQN]
    E --> H[✅ Meilleur pour\nCorrelations]
    F --> I[⚠ Sensible\naux outliers]
```

**Code de normalisation :**

```python
def normalize_features(df, window=50):
    """Normalisation rolling z-score pour chaque feature"""
    normalized = pd.DataFrame()
    for col in ['open', 'high', 'low', 'close', 'volume']:
        rolling_mean = df[col].rolling(window).mean()
        rolling_std = df[col].rolling(window).std()
        normalized[col] = (df[col] - rolling_mean) / (rolling_std + 1e-8)
    return normalized.dropna()
```

### 3.4 Simulation Réaliste des Frais

```python
class CryptoAccount:
    def __init__(self, balance=10000, maker_fee=0.001, taker_fee=0.001):
        self.balance = balance
        self.maker_fee = maker_fee  # 0.1% Binance
        self.taker_fee = taker_fee  # 0.1% Binance

    def calculate_slippage(self, price, size, is_market_order=True):
        """Simulation du slippage (0.01-0.05% sur BTC)"""
        slippage_pct = 0.0002 if is_market_order else 0.0
        return price * (1 + slippage_pct)

    def open_long(self, price, pct_balance=0.5):
        fee = price * pct_balance * self.taker_fee
        cost = price * pct_balance + fee
        # ... logique position

    def close_position(self, entry_price, exit_price, units):
        gross_pnl = (exit_price - entry_price) * units
        fee = exit_price * abs(units) * self.taker_fee
        net_pnl = gross_pnl - fee
        return net_pnl
```

---

## 4. Niveau 2 — Améliorations Majeures (1-3 Mois)

### 4.1 Features Techniques Enrichies

```python
import ta  # Technical Analysis library

def create_crypto_features(df, lookback=20):
    features = {}

    # Tendance
    features['ema_9'] = ta.trend.ema_indicator(df.close, 9)
    features['ema_21'] = ta.trend.ema_indicator(df.close, 21)
    features['macd'] = ta.trend.macd(df.close)
    features['macd_signal'] = ta.trend.macd_signal(df.close)
    features['adx'] = ta.trend.adx(df.high, df.low, df.close)

    # Momentum
    features['rsi'] = ta.momentum.rsi(df.close, 14)
    features['stoch_k'] = ta.momentum.stoch(df.high, df.low, df.close)
    features['cci'] = ta.trend.cci(df.high, df.low, df.close)

    # Volatilité
    features['atr'] = ta.volatility.average_true_range(df.high, df.low, df.close)
    features['bb_upper'] = ta.volatility.bollinger_hband(df.close)
    features['bb_lower'] = ta.volatility.bollinger_lband(df.close)
    features['bb_width'] = (features['bb_upper'] - features['bb_lower']) / df.close

    # Volume
    features['volume_sma'] = df.volume.rolling(20).mean()
    features['volume_ratio'] = df.volume / features['volume_sma']
    features['obv'] = ta.volume.on_balance_volume(df.close, df.volume)

    # Crypto Spécifique
    features['funding_rate'] = df.get('funding_rate', 0)  # si disponible
    features['open_interest'] = df.get('open_interest', 0)

    return pd.DataFrame(features).dropna()
```

### 4.2 Reward Engineering — Sharpe-Like Reward

```mermaid
flowchart TD
    A[Calcul Reward Amélioré] --> B[P&L de la trade\ncomposante principale]
    A --> C[Pénalité frais\n× taker_fee]
    A --> D[Pénalité durée\n× holding_penalty]
    A --> E[Bonus Sharpe\nr / std récompenses récentes]
    A --> F[Pénalité drawdown\nsi > max_drawdown_threshold]

    B --> G["reward = α·pnl_pct\n- β·fees\n- γ·holding_time\n+ δ·sharpe_component\n- θ·drawdown_excess"]
    C --> G
    D --> G
    E --> G
    F --> G

    G --> H[Signal normalisé\nentre -1 et +1]
```

```python
class CryptoRewardEngine:
    def __init__(self, alpha=1.0, beta=2.0, gamma=0.001, delta=0.5):
        self.alpha = alpha   # Poids P&L
        self.beta = beta     # Poids pénalité frais
        self.gamma = gamma   # Pénalité par pas de holding
        self.delta = delta   # Bonus composante Sharpe
        self.recent_rewards = []

    def compute_reward(self, pnl_pct, fees_paid, holding_steps, max_drawdown_exceeded):
        reward = self.alpha * pnl_pct
        reward -= self.beta * fees_paid
        reward -= self.gamma * holding_steps

        # Composante Sharpe
        if len(self.recent_rewards) > 10:
            mean_r = np.mean(self.recent_rewards[-50:])
            std_r = np.std(self.recent_rewards[-50:]) + 1e-8
            sharpe = mean_r / std_r
            reward += self.delta * sharpe

        # Pénalité drawdown
        if max_drawdown_exceeded:
            reward -= 0.5

        self.recent_rewards.append(reward)
        return np.clip(reward, -10, 10)  # Clipping
```

### 4.3 Espace d'Actions Étendu pour Crypto

```mermaid
flowchart TD
    subgraph ACTUEL["❌ Actions actuelles"]
        A[BUY\nSELL\nSTOP\nCLOSE]
    end

    subgraph ETENDU["✅ Actions étendues - Crypto"]
        B[LONG_FULL\n100% capital]
        C[LONG_HALF\n50% capital]
        D[SHORT_FULL\n100% capital levier]
        E[SHORT_HALF\n50% capital levier]
        F[CLOSE_ALL\nFermer toutes positions]
        G[HOLD\nMaintenir position]
        H[REDUCE_LONG\nDiminuer exposition]
        I[REDUCE_SHORT\nDiminuer exposition]
    end

    style ACTUEL fill:#3a1a1a,color:#fff
    style ETENDU fill:#1a3a1a,color:#fff
```

### 4.4 Prioritized Experience Replay (PER)

```python
class PrioritizedReplayBuffer:
    """
    Amélioration critique : les transitions avec erreur TD élevée
    sont échantillonnées plus souvent → apprentissage accéléré
    """
    def __init__(self, capacity, alpha=0.6, beta=0.4):
        self.capacity = capacity
        self.alpha = alpha  # Priorité d'échantillonnage
        self.beta = beta    # Correction importance sampling
        self.tree = SumTree(capacity)  # Structure de données efficace

    def add(self, state, action, reward, next_state, done, td_error=1.0):
        priority = (abs(td_error) + 1e-6) ** self.alpha
        self.tree.add(priority, (state, action, reward, next_state, done))

    def sample(self, batch_size):
        # Échantillonnage proportionnel aux priorités
        batch, indices, weights = [], [], []
        segment = self.tree.total / batch_size

        for i in range(batch_size):
            s = random.uniform(segment * i, segment * (i+1))
            idx, priority, data = self.tree.get(s)
            weight = (priority / self.tree.min) ** (-self.beta)
            batch.append(data)
            indices.append(idx)
            weights.append(weight)

        return batch, indices, np.array(weights)
```

---

## 5. Niveau 3 — Architecture Expert (3-12 Mois)

### 5.1 Architecture Transformer pour Séries Temporelles

```mermaid
flowchart TD
    subgraph INPUT["📥 Input - 100 bougies × 30 features"]
        A[Séquence temporelle\nt-99, t-98, ..., t]
    end

    subgraph EMBED["Embedding"]
        B[Linear Projection\n30 → 128 dims]
        C[Positional Encoding\ntemporel]
    end

    subgraph ATTENTION["🧠 Transformer Encoder × 4"]
        D[Multi-Head Attention\n8 têtes]
        E[Layer Normalization]
        F[Feed-Forward\n128 → 512 → 128]
        G[Layer Normalization]
    end

    subgraph HEAD["🎯 Decision Head"]
        H[Global Average Pooling]
        I[Dense 64 ReLU]
        J[Q-values 8 actions]
    end

    A --> B --> C --> D
    D --> E --> F --> G
    G -.->|résidu| D
    G --> H --> I --> J
```

### 5.2 Détection des Régimes de Marché

```python
class MarketRegimeDetector:
    """
    Classifie le marché en: BULL_TRENDING, BEAR_TRENDING,
    SIDEWAYS, HIGH_VOL, LOW_VOL
    pour adapter la stratégie DQN
    """
    def detect(self, df, lookback=50):
        returns = df['close'].pct_change()

        # Tendance
        ema_fast = df['close'].ewm(9).mean()
        ema_slow = df['close'].ewm(21).mean()
        trend = 1 if ema_fast.iloc[-1] > ema_slow.iloc[-1] else -1

        # Volatilité
        vol = returns.rolling(lookback).std() * np.sqrt(365*24*12)  # Annual
        current_vol = vol.iloc[-1]

        if trend > 0 and current_vol < 0.8:
            return 'BULL_TRENDING'
        elif trend < 0 and current_vol < 0.8:
            return 'BEAR_TRENDING'
        elif current_vol > 1.5:
            return 'HIGH_VOL'
        else:
            return 'SIDEWAYS'
```

### 5.3 Features On-Chain (Crypto Spécifique)

```mermaid
flowchart LR
    A[Sources On-Chain] --> B[Glassnode API]
    A --> C[CryptoQuant]
    A --> D[Nansen]

    B --> E[Exchange Whale Ratio\nentrants/sortants d'exchange]
    B --> F[SOPR\nSpent Output Profit Ratio]
    C --> G[Exchange Inflow\nflux entrants BTC]
    C --> H[Miners Revenue]
    D --> I[Smart Money\ndéplacements wallets labellisés]

    E --> J[Feature Vector\nOn-chain enrichi]
    F --> J
    G --> J
    H --> J
    I --> J
    J --> K[DQN Agent\nSignaux supplémentaires]
```

---

## 6. Backtesting Rigoureux

### 6.1 Walk-Forward Validation

```mermaid
flowchart LR
    A[2 ans de données] --> B[Découpage Walk-Forward]
    B --> C[Fenêtre 1\nTrain: janv-juin\nTest: juillet]
    B --> D[Fenêtre 2\nTrain: févr-juil\nTest: août]
    B --> E[Fenêtre N\nTrain: N-6 mois\nTest: N+1 mois]

    C --> F[Performance agrégée\nNon-biaisée]
    D --> F
    E --> F

    F --> G[Métriques finales\nSharpe Ratio\nCalmar Ratio\nMax Drawdown\nWin Rate]
```

### 6.2 Métriques de Performance Recommandées

| Métrique          | Formule                       | Seuil Acceptable | Bon   |
| ----------------- | ----------------------------- | ---------------- | ----- |
| **Sharpe Ratio**  | ret_annualisé / vol           | > 1.0            | > 1.5 |
| **Calmar Ratio**  | ret_annualisé / max_drawdown  | > 0.5            | > 1.0 |
| **Max Drawdown**  | Perte max peak-to-trough      | < 30%            | < 15% |
| **Win Rate**      | Trades gagnants / Total       | > 45%            | > 55% |
| **Profit Factor** | Gains totaux / Pertes totales | > 1.2            | > 1.5 |
| **Sortino Ratio** | ret / downside_vol            | > 1.0            | > 1.5 |

---

## 7. Architecture Système — Crypto Trading Bot

```mermaid
flowchart TD
    subgraph DATA["📊 Data Layer"]
        A[Binance WebSocket\nOHLCV temps réel]
        B[Glassnode API\nOn-chain data]
        C[Alternative.me\nFear & Greed Index]
    end

    subgraph FEAT["⚙️ Feature Layer"]
        D[Feature Engineering\nIndicateurs tech]
        E[Normalisation\nRolling z-score]
        F[Séquence temporelle\nLookback 100 bougies]
    end

    subgraph AGENT["🧠 Agent DQN"]
        G[Transformer DQN\nou Rainbow DQN]
        H[Replay Buffer PER]
        I[Target Network]
    end

    subgraph RISK["🛡️ Risk Management"]
        J[Position Sizing\nKelly Criterion ou fixe]
        K[Stop-Loss dynamique\nATR-based]
        L[Max Drawdown Guard\nEmergency exit]
    end

    subgraph EXEC["🚀 Execution Layer"]
        M[Binance API REST]
        N[Order Manager\nMarket / Limit]
        O[Slippage Monitor]
    end

    DATA --> FEAT --> AGENT
    AGENT -->|décision| RISK
    RISK -->|ordre validé| EXEC
    EXEC -->|confirmation| DATA
```

---

## 8. Roadmap Implémentation Crypto

```mermaid
gantt
    title Roadmap DQN Crypto — 12 mois
    dateFormat  YYYY-MM

    section Phase 1 Quick Wins
    Migration PyTorch           :a1, 2026-03, 2w
    Collecte données 2 ans      :a2, 2026-03, 1w
    Normalisation + frais       :a3, after a2, 1w
    Stop-Loss basique           :a4, after a3, 1w
    Backtesting initial         :a5, after a4, 2w

    section Phase 2 Améliorations
    Features techniques 30+     :b1, 2026-04, 3w
    Reward Sharpe-based         :b2, after b1, 2w
    DDQN + PER                  :b3, after b2, 3w
    Multi-asset BTC ETH SOL     :b4, after b3, 3w
    Walk-forward validation     :b5, after b4, 2w

    section Phase 3 Expert
    Architecture Transformer    :c1, 2026-07, 6w
    On-chain features           :c2, after c1, 4w
    Régimes de marché           :c3, after c2, 3w
    Paper trading live          :c4, after c3, 4w
    Production deployment       :c5, after c4, 4w
```

---

> ⚠️ **Avertissement :** Le trading algorithmique comporte des risques significatifs. Les performances en backtesting ne garantissent pas des résultats futurs. Commencer toujours en paper trading avant de risquer du capital réel.
