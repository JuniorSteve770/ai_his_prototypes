# 📈 Plan d'Amélioration — Application au Marché Forex

> **Marchés ciblés :** EUR/USD, GBP/USD, USD/JPY, XAU/USD (Gold)  
> **Brokers cibles :** OANDA, Interactive Brokers, Darwinex, Pepperstone  
> **Horizons :** Intraday (15min-4h), Swing (1j-1sem)  
> **Base :** Amélioration du Forex-DQN-master

---

## 1. Contexte Marché Forex 2025-2026

### Caractéristiques du Marché Forex Actuel

```mermaid
flowchart TD
    ROOT([Forex 2025])
    ROOT --> STR[Structure]
    ROOT --> SES[Sessions]
    ROOT --> CAT[Catalyseurs 2025]
    ROOT --> RSK[Risques]

    STR --> S1[5T$ quotidiens de volume]
    STR --> S2[OTC décentralisé]
    STR --> S3[Banques centrales dominant]
    STR --> S4[Algorithmes ~70% du volume]

    SES --> SE1[Asie Tokyo 00h-09h UTC]
    SES --> SE2[Europe London 08h-17h UTC]
    SES --> SE3[Amérique NY 13h-22h UTC]
    SES --> SE4[Chevauchements clés]

    CAT --> C1[Politique monétaire FED BCE BoJ]
    CAT --> C2[Géopolitique Ukraine Moyen-Orient]
    CAT --> C3[USD fort ou faible]
    CAT --> C4[Carry trade débouclement]

    RSK --> R1[Black swans SNB 2015]
    RSK --> R2[Spreads variables news]
    RSK --> R3[Re-quote pendant NFP]
    RSK --> R4[Rollover overnight]
```

### Calendrier Économique — Événements Clés

| Événement         | Fréquence       | Impact typique       | Action recommandée       |
| ----------------- | --------------- | -------------------- | ------------------------ |
| NFP (US Payrolls) | Mensuel 1er ven | ±50-100 pips EUR/USD | Éviter 30min avant/après |
| FOMC Decision     | 8x/an           | ±80-150 pips         | Pas de position ouverte  |
| BCE/BoE/BoJ       | 8x/an           | ±50-100 pips         | Réduire exposition       |
| CPI US            | Mensuel         | ±40-80 pips          | Vigilance accrue         |
| GDP révisions     | Trimestriel     | ±20-50 pips          | Monitoring               |

---

## 2. Plan d'Amélioration — Architecture DQN Forex

### 2.1 Lacunes Critiques du Forex-DQN-master → Corrections

```mermaid
flowchart TD
    subgraph ACTUEL["❌ Problèmes actuels"]
        A1[Learning rate = 0.9\ntrop élevé]
        A2[Epsilon inversé\nconvention non-standard]
        A3[SHOW_HAND seul\ntout le capital = risque max]
        A4[Pas de spread\n0 pip de frais]
        A5[2 semaines données\nJan 2017 seulement]
        A6[Pas de stop-loss]
    end

    subgraph CORR["✅ Corrections prioritaires"]
        B1[LR = 0.0001 à 0.001\navec scheduler]
        B2[Epsilon standard\n1.0 → 0.01 décroissant]
        B3[Position sizing\n1% à 5% du capital]
        B4[Spread dynamique\n0.5-2 pips selon session]
        B5[3-5 ans données\nMultiples paires]
        B6[ATR stop-loss\n1.5x à 2x ATR]
    end

    A1 -.->|corriger| B1
    A2 -.->|corriger| B2
    A3 -.->|corriger| B3
    A4 -.->|corriger| B4
    A5 -.->|corriger| B5
    A6 -.->|corriger| B6

    style ACTUEL fill:#3a1a1a,color:#fff
    style CORR fill:#1a3a1a,color:#fff
```

---

## 3. Niveau 1 — Corrections Fondamentales (2-4 Semaines)

### 3.1 Collecte de Données Forex Réalistes

```python
import oandapyV20
import pandas as pd
from oandapyV20.endpoints.instruments import InstrumentsCandles

def fetch_forex_ohlcv(instrument, granularity, count, broker_token):
    """
    Utilise l'API OANDA pour données historiques avec spreads
    Instruments: EUR_USD, GBP_USD, USD_JPY, XAU_USD
    Granularité: M5, M15, H1, H4, D
    """
    client = oandapyV20.API(access_token=broker_token)
    params = {
        "granularity": granularity,
        "count": count,
        "price": "BA"  # Bid et Ask (pas seulement mid)
    }
    r = InstrumentsCandles(instrument, params=params)
    client.request(r)

    data = []
    for candle in r.response['candles']:
        if candle['complete']:
            data.append({
                'time': candle['time'],
                'bid_open': float(candle['bid']['o']),
                'bid_close': float(candle['bid']['c']),
                'ask_open': float(candle['ask']['o']),
                'ask_close': float(candle['ask']['c']),
                # Spread moyen en pips
                'spread_pips': (float(candle['ask']['c']) - float(candle['bid']['c'])) * 10000
            })
    return pd.DataFrame(data)
```

### 3.2 Simulation de Compte Réaliste (Remplace account.py)

```python
class ForexAccountRealistic:
    def __init__(
        self,
        balance=10000,      # USD
        leverage=30,        # CFD Europe : max 30:1
        risk_pct=0.02,      # 2% du capital par trade
        spread_pips=1.0,    # Spread moyen EUR/USD
        commission_per_lot=7.0  # 7$ aller-retour typique
    ):
        self.balance = balance
        self.leverage = leverage
        self.risk_pct = risk_pct
        self.spread_pips = spread_pips
        self.commission = commission_per_lot
        self.position = None
        self.max_drawdown = 0
        self.peak_balance = balance

    def calculate_position_size(self, entry, stop_loss_pips):
        """
        Position sizing basé sur le risque (Kelly simplifié)
        Risque $ = balance × risk_pct
        Taille lot = risque $ / (stop_loss_pips × pip_value)
        """
        risk_amount = self.balance * self.risk_pct
        pip_value = 10  # pour 1 lot standard EUR/USD
        lot_size = risk_amount / (stop_loss_pips * pip_value)
        return min(lot_size, self.balance * self.leverage / (entry * 100000))

    def open_position(self, direction, entry_price, stop_loss_pips, take_profit_pips):
        lot_size = self.calculate_position_size(entry_price, stop_loss_pips)

        # Coût d'entrée (spread + commission)
        spread_cost = self.spread_pips * 10 * lot_size  # en USD
        commission_cost = self.commission * lot_size
        entry_cost = spread_cost + commission_cost

        self.position = {
            'direction': direction,
            'entry_price': entry_price,
            'lot_size': lot_size,
            'stop_loss': entry_price - stop_loss_pips * 0.0001 * (1 if direction == 'BUY' else -1),
            'take_profit': entry_price + take_profit_pips * 0.0001 * (1 if direction == 'BUY' else -1),
            'entry_cost': entry_cost
        }

        return -entry_cost  # Reward négatif représentant le coût d'entrée
```

### 3.3 Correction du Mécanisme Epsilon

```python
# ❌ Actuel : epsilon monte de 0 à 1 (inversé)
# self.epsilon = epsilon + increment  # monte vers 1 = exploitation

# ✅ Correct : epsilon descend de 1 à 0.01 (convention standard)
class EpsilonScheduler:
    def __init__(self, start=1.0, end=0.01, decay_steps=50000):
        self.start = start
        self.end = end
        self.decay_steps = decay_steps
        self.step = 0

    def get_epsilon(self):
        """Epsilon décroît linéairement de 1.0 à 0.01"""
        epsilon = self.start - (self.start - self.end) * min(1.0, self.step / self.decay_steps)
        self.step += 1
        return epsilon

    def should_explore(self):
        return random.random() < self.get_epsilon()
```

---

## 4. Niveau 2 — Features Forex Enrichies (1-3 Mois)

### 4.1 Features Techniques Spécifiques Forex

```mermaid
flowchart TD
    subgraph PRICE["Prix & Structure"]
        A[OHLC bid/ask\nmid point]
        B[Spread instantané\nen pips]
        C[Returns log\n5min à 4h]
    end

    subgraph TREND["Indicateurs Tendance"]
        D[EMA 9-21-50-200]
        E[ADX 14\nforce tendance]
        F[Ichimoku Cloud\ntko + kijun + chikou]
    end

    subgraph MOMENTUM["Momentum"]
        G[RSI 14\nsurachat/survente]
        H[Stochastic K D\n14-3-3]
        I[MACD 12-26-9]
    end

    subgraph VOLATILITY["Volatilité"]
        J[ATR 14\npour stop-loss]
        K[Bollinger Bands\nwidth + %B]
        L[Historical Vol\n20j annualisée]
    end

    subgraph FOREX_SPECIFIC["Forex Spécifique"]
        M[Session flag\nAsie London NY]
        N[Jour semaine\nlundi…vendredi]
        O[Minutes avant news\ncalendar économique]
        P[Taux directeurs\ndifférentiel i*]
        Q[DXY tendance\nForce dollar]
    end

    PRICE --> STATE[Feature Vector\n50-100 features]
    TREND --> STATE
    MOMENTUM --> STATE
    VOLATILITY --> STATE
    FOREX_SPECIFIC --> STATE
```

### 4.2 Stop-Loss Dynamique Basé sur ATR

```python
class ATRStopLossManager:
    """
    Stop-loss dynamique : s'adapte à la volatilité du marché
    ATRxN pips de distance selon le timeframe
    """
    def __init__(self, atr_multiplier_sl=1.5, atr_multiplier_tp=2.5):
        self.sl_mult = atr_multiplier_sl
        self.tp_mult = atr_multiplier_tp

    def calculate_stops(self, current_price, atr, direction):
        """
        ATR 14 periodes sur M15 / H1 / H4
        SL = prix ± 1.5 × ATR
        TP = prix ± 2.5 × ATR (ratio 1:1.67)
        """
        atr_pips = atr * 10000  # Convertir en pips EUR/USD

        if direction == 'BUY':
            stop_loss = current_price - (atr_pips * self.sl_mult) * 0.0001
            take_profit = current_price + (atr_pips * self.tp_mult) * 0.0001
        else:  # SELL
            stop_loss = current_price + (atr_pips * self.sl_mult) * 0.0001
            take_profit = current_price - (atr_pips * self.tp_mult) * 0.0001

        return stop_loss, take_profit

    def trailing_stop(self, position, current_price, atr):
        """Trail le stop-loss de 1x ATR derrière le prix"""
        trail_distance = atr * self.sl_mult

        if position['direction'] == 'BUY':
            new_sl = current_price - trail_distance
            if new_sl > position['stop_loss']:
                position['stop_loss'] = new_sl  # Monter le SL
        else:
            new_sl = current_price + trail_distance
            if new_sl < position['stop_loss']:
                position['stop_loss'] = new_sl  # Baisser le SL

        return position
```

### 4.3 Filtrage des Événements Économiques

```python
import requests
from datetime import datetime, timedelta

class EconomicCalendarFilter:
    """
    Évite de trader pendant les publications économiques majeures
    Source: ForexFactory ou Investing.com API
    """
    HIGH_IMPACT_EVENTS = ['NFP', 'FOMC', 'CPI', 'GDP', 'BCE', 'BoE', 'BoJ']

    def is_safe_to_trade(self, currency_pair, current_time):
        """
        Retourne False 30min avant et 30min après un événement à impact élevé
        """
        upcoming_events = self.get_events_in_window(
            currency=currency_pair[:3],  # EUR, GBP, USD...
            start=current_time - timedelta(minutes=30),
            end=current_time + timedelta(minutes=30)
        )

        for event in upcoming_events:
            if event['impact'] == 'HIGH' or event['name'] in self.HIGH_IMPACT_EVENTS:
                return False

        return True

    def news_mask_reward(self, reward, is_news_period):
        """Masque les récompenses pendant les news (signal bruité)"""
        if is_news_period:
            return reward * 0.1  # Réduire fortement l'impact sur l'apprentissage
        return reward
```

---

## 5. Niveau 3 — Stratégies Avancées (3-12 Mois)

### 5.1 Multi-Paires avec Analyse de Corrélation

```mermaid
flowchart TD
    subgraph PAIRS["Paires Tradées"]
        A[EUR/USD\nPrincipale]
        B[GBP/USD\nCorrélée +0.85]
        C[USD/JPY\nCorrélée -0.65]
        D[XAU/USD\nSafe Haven]
    end

    subgraph AGENT["DQN Multi-Asset"]
        E[Agent Centralisé\nOFERTA: partage d'info\nentre paires]
        F[Matriz Corrélations\ndynamique 20j]
    end

    subgraph RISK["Gestion Risque Portefeuille"]
        G[Exposition totale\n< 3% du capital]
        H[Corrélation check\npos EUR + pos GBP = doublon?]
        I[Currency Exposure\nUSD max 40% du portefeuille]
    end

    A --> E
    B --> E
    C --> E
    D --> E

    E --> F
    F --> G
    G --> H
    H --> I
```

### 5.2 Architecture LSTM + DQN pour Forex

```python
import torch
import torch.nn as nn

class ForexLSTMDQN(nn.Module):
    """
    LSTM pour capturer la mémoire des tendances Forex
    + DQN pour la prise de décision
    """
    def __init__(self, n_features, sequence_len, n_actions, hidden_size=128, n_lstm_layers=2):
        super().__init__()

        self.sequence_len = sequence_len

        # LSTM pour capturer les dépendances temporelles
        self.lstm = nn.LSTM(
            input_size=n_features,
            hidden_size=hidden_size,
            num_layers=n_lstm_layers,
            dropout=0.2,
            batch_first=True
        )

        # Dueling DQN heads
        self.fc_value = nn.Sequential(
            nn.Linear(hidden_size, 64),
            nn.ReLU(),
            nn.Linear(64, 1)  # V(s)
        )

        self.fc_advantage = nn.Sequential(
            nn.Linear(hidden_size, 64),
            nn.ReLU(),
            nn.Linear(64, n_actions)  # A(s,a)
        )

    def forward(self, x):
        # x: [batch, sequence_len, n_features]
        lstm_out, (h_n, c_n) = self.lstm(x)
        last_hidden = lstm_out[:, -1, :]  # Dernier pas de temps

        value = self.fc_value(last_hidden)
        advantage = self.fc_advantage(last_hidden)

        # Q = V + (A - mean(A)) — Dueling architecture
        q_values = value + (advantage - advantage.mean(dim=1, keepdim=True))
        return q_values
```

### 5.3 Intégration Sessions Forex

```mermaid
flowchart LR
    subgraph ASIE["Asie - Tokyo 00h-09h UTC"]
        A[Range Trading\nFaible volatilite\nEviter EUR/USD]
    end
    subgraph LONDON["Europe - London 08h-17h UTC"]
        B[Trend Following\nBons volumes\nBreakout a 08h]
    end
    subgraph OVERLAP["Overlap London-NY 13h-17h"]
        D[Meilleure liquidite\nSpread minimum\nSignaux forts]
    end
    subgraph NY["Amerique - NY 13h-22h UTC"]
        C[Momentum Trading\nUSD pairs actifs]
    end
    ASIE --> LONDON --> OVERLAP
    NY --> OVERLAP

```

```python
def get_session_weight(current_utc_hour):
    """Pondération de l'action slon la session de marché"""
    # Overlap London-NY: meilleure liquidité, spread min, signal fort
    if 13 <= current_utc_hour < 17:
        return {'action_multiplier': 1.0, 'spread_factor': 0.8, 'session': 'LONDON_NY'}
    # Session London: bons volumes
    elif 8 <= current_utc_hour < 13:
        return {'action_multiplier': 0.9, 'spread_factor': 0.9, 'session': 'LONDON'}
    # Session NY: OK pour USD pairs
    elif 17 <= current_utc_hour < 22:
        return {'action_multiplier': 0.85, 'spread_factor': 1.0, 'session': 'NEW_YORK'}
    # Session Asie: éviter EUR/USD, préférer JPY
    elif 0 <= current_utc_hour < 8:
        return {'action_multiplier': 0.5, 'spread_factor': 1.5, 'session': 'ASIA'}
    # Nuit: éviter
    else:
        return {'action_multiplier': 0.1, 'spread_factor': 3.0, 'session': 'OFF_HOURS'}
```

---

## 6. Pipeline Live Trading Forex

```mermaid
flowchart TD
    subgraph DATA["📊 Data Layer"]
        A[OANDA WebSocket\nBid/Ask temps réel]
        B[Calendrier économique\nAPI automatique]
        C[DXY Dollar Index\ncomme feature globale]
    end

    subgraph PREP["⚙️ Préparation"]
        D[Feature Engineering\n50+ indicateurs]
        E[News Filter\nÉviter 30min autour events]
        F[Session Detector\nAsie London NY Overlap]
    end

    subgraph DECISION["🧠 Agent LSTM-DQN"]
        G[Sequence 50 bougies\n× 50 features]
        H[Q-values 6 actions\nBUY SELL HOLD\nCLOSE ADD SL-ADJUST]
    end

    subgraph RISK["🛡️ Risk Layer"]
        I[Position Sizing\n1-2% capital par trade]
        J[ATR Stop-Loss\n1.5× ATR dynamique]
        K[Portfolio Check\nCorrelation + exposure]
        L[Emergency Stop\n>5% drawdown journalier]
    end

    subgraph EXEC["🚀 Exécution"]
        M[OANDA REST API]
        N[Ordre Limit ou Market\nselon liquidité]
        O[Trade Journal\nlog toutes les trades]
    end

    DATA --> PREP --> DECISION --> RISK --> EXEC
    EXEC -->|feedback| DATA
    L -->|circuit breaker| END([⛔ Trading arrêté])
```

---

## 7. Métriques de Performance Forex

| Métrique              | Définition                  | Seuil Minimum | Cible           |
| --------------------- | --------------------------- | ------------- | --------------- |
| **Pips gagnés/mois**  | Net après spread+commission | > 50 pips     | > 200 pips      |
| **Win Rate**          | % trades positifs           | > 40%         | > 52%           |
| **Risk-Reward moyen** | TP/SL moyen                 | > 1.5:1       | > 2:1           |
| **Sharpe Ratio**      | Rendement/Volatilité        | > 1.0         | > 1.5           |
| **Max Drawdown**      | Perte maximale cumulée      | < 15%         | < 8%            |
| **Profit Factor**     | Gains bruts / Pertes brutes | > 1.3         | > 1.6           |
| **Trades/Mois**       | Fréquence                   | 20-200        | Selon stratégie |

---

## 8. Roadmap Implémentation Forex

```mermaid
gantt
    title Roadmap DQN Forex — 12 mois
    dateFormat  YYYY-MM

    section Phase 1 Corrections
    Migration PyTorch           :a1, 2026-03, 2w
    Fix epsilon + LR            :a2, 2026-03, 1w
    Données OANDA 3 ans         :a3, after a2, 2w
    Spread + commission réels   :a4, after a3, 1w
    Stop-loss ATR               :a5, after a4, 1w
    Backtesting initial         :a6, after a5, 2w

    section Phase 2 Enrichissement
    50+ features tech           :b1, 2026-05, 3w
    Filtre news économiques     :b2, after b1, 2w
    Session Forex awareness     :b3, after b2, 2w
    LSTM-DQN architecture       :b4, after b3, 4w
    Multi-paires 4 paires       :b5, after b4, 3w
    Walk-forward 1 an           :b6, after b5, 2w

    section Phase 3 Production
    Risk management avancé      :c1, 2026-08, 3w
    Paper trading OANDA live    :c2, after c1, 6w
    Analyse résultats paper     :c3, after c2, 2w
    Live trading small size     :c4, after c3, 8w
    Scale up si validé          :c5, after c4, 4w
```

---

> ⚠️ **Réglementation :** En Europe (MIF II), le levier sur Forex est limité à 30:1 pour les particuliers. Vérifiez les exigences réglementaires de votre pays avant de déployer.  
> ⚠️ **Risk Management :** Ne jamais risquer plus de 1-2% du capital par trade, et 5% au total par jour.
