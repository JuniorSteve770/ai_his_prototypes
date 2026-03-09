# Référence Détaillée des Modules Système
> **Guide Complet de l'Architecture & Logique Interne**

Ce document explore en profondeur chaque "boîte noire" du système. Il explique le *comment* et le *pourquoi* de chaque module, servant de bible pour le développement et le débogage.

---

## 1. 📡 Module d'Ingestion (Data Feeds)

**Rôle** : Siphonner les données du marché et s'assurer qu'elles sont propres avant tout traitement.

### Composants Internes
*   **Connecteur MT5 (Windows Only)** : Utilise la librairie `MetaTrader5` python pour extraire les ticks/candles en temps réel.
*   **Connecteur REST/Websocket** : Pour les exchanges crypto (Binance/Bybit) ou fournisseurs de données (Polygon.io).
*   **Normalisateur** : Convertit tout format entrant en format système standard :
    *   `timestamp` (UTC datetime)
    *   `open, high, low, close` (Float64)
    *   `volume` (Float64)

### Logique de "Gap Detection"
Si le flux s'arrête (perte de connexion), le module marque la donnée comme "Stale" (Périmée).
*   *Seuil critique* : Si `last_tick_time > 5 minutes` (paramétrable), le système passe en mode `SAFE_MODE` (plus de nouveaux trades).

---

## 2. ⚙️ Feature Engine (Le Moteur de Calcul)

**Rôle** : Usine à signaux. Prend des bougies, sort des indicateurs. Ne prend JAMAIS de décision de trading.

### Architecture des Agents
Tous les agents héritent d'une classe `BaseAgent`.

```python
class BaseAgent:
    def compute(self, candles: DataFrame) -> dict:
        # 1. Validation (Données suffisantes ?)
        # 2. Calcul (Pandas/TA-Lib)
        # 3. Formatage (JSON standard)
        pass
```

### Détail des Agents Spécifiques

#### A. Agent SMA (Trend Follower)
*   **Timeframes** : M15, H1, H4, D1.
*   **Calculs** :
    *   `SMA_Fast` (ex: 20 périodes) vs `SMA_Slow` (ex: 50 périodes).
    *   `Angle` : Pente de la moyenne mobile (détermine la force de la tendance).
    *   `Distance` : Écart du prix actuel vs SMA (détection d'extensions excessives).
*   **États produits** : `BULLISH_TREND`, `BEARISH_TREND`, `RANGING`, `EXTENDED`.

#### B. Agent MACD (Momentum)
*   **Responsabilité** : Identifier les changements de dynamique avant qu'ils ne soient visibles sur le prix.
*   **Calculs** : Histogramme et lignes Signal/MACD.
*   **Détection Spéciale** : **Divergences**. (Ex: Prix fait un plus haut, MACD fait un plus bas = Retournement imminent).

#### C. Agent Stochastique (Cycles)
*   **Responsabilité** : Identifier les points d'entrée optimaux dans une tendance existante.
*   **Logique** : "Acheter en tendance haussière MAIS seulement quand le Stoch est en survente (<20)".

#### D. Agent Price Action (Bougies)
*   **Responsabilité** : Analyse de la structure immédiate.
*   **Patterns Supportés** :
    *   *Pinbar / Hammer* (Rejet de prix).
    *   *Engulfing* (Avalante - Force brutale).
    *   *Inside Bar* (Compression de volatilité).

---

## 3. 🛡️ Risk Engine (Le Gestionnaire de Risque)

**Rôle** : Garde-fou mathématique. Il ne se soucie pas de savoir si le trade est "beau", il vérifie s'il est "dangereux".

### Sous-Modules Clés

1.  **Calculateur de Volatilité (ATR & StdDev)**
    *   Mesure l'amplitude moyenne des mouvements récents.
    *   **Impact** : Détermine la distance du Stop Loss. (Plus c'est volatil, plus le stop est loin, plus la taille du lot est petite).

2.  **Matrice de Corrélation**
    *   Vérifie si on est déjà exposé au même risque.
    *   *Règle* : Si on est Long sur `EURUSD`, interdiction d'acheter `GBPUSD` si corrélation > 0.85.

3.  **Calculateur d'Exposition (Exposure Manager)**
    *   Vérifie le levier global du compte.
    *   Vérifie le Drawdown journalier actuel. Si `DailyLoss > 2%` : **Arrêt d'urgence**.

---

## 4. 🧠 Orchestrator (Le Cerveau)

**Rôle** : Fusion de données et Prise de Décision.

### Pipeline de Décision (Step-by-Step)

1.  **Step 1 : Scan Global**
    *   L'orchestrateur demande au Feature Store : "Donne-moi le dernier état de tous les actifs".

2.  **Step 2 : Filtre "Hard" (Pré-sélection)**
    *   Éliminer les actifs avec : Spread trop élevé, Données manquantes, ou Volatilité extrême.

3.  **Step 3 : Scoring Multi-Factoriel**
    *   Chaque actif reçoit une note sur 100.
    *   *Formule (Simplifiée)* :
        $$ Score = (Trend_{H4} \times 0.4) + (Momentum_{H1} \times 0.3) + (Pattern_{M15} \times 0.3) $$

4.  **Step 4 : Sélection Finale**
    *   On garde les Top 3 actifs.
    *   On vérifie avec le Risk Engine ("A-t-on le budget pour 3 trades ?") et le Backtesting Engine ("Ce pattern est-il historiquement validé ?").

---

## 5. 🧪 Backtesting Engine (La Mémoire du Marché)

**Rôle** : Le laboratoire + la mémoire longue durée du système.
Il rejoue plusieurs années d’historique afin de découvrir, mesurer et sauvegarder les patterns de marché réellement exploitables.

👉 Ce module ne sert pas seulement à calculer un P&L.
Il sert à construire une mémoire structurée qui devient ensuite un motif de validation ou de rejet en live.

### Objectifs du Backtesting Engine

1.  **Rejouer l’architecture complète sur historique**
    *   On rejoue les mêmes agents (Candle, SMA, MACD, Stoch) sur plusieurs années.
    *   On rejoue les mêmes timeframes (ex: M15, H1, H4, D1).
    *   On rejoue la même logique d’orchestrateur (scoring, filtres hard).
    *   *But* : être sûr que la mémoire construite correspond exactement à la logique live.

2.  **Créer une base de connaissances (Market Memory)**
    *   Identifier des structures récurrentes et les enregistrer.
    *   Exemple de pattern : "H4 trend bullish + H1 MACD positive + M15 stoch oversold = Probabilité haussière 62%".

3.  **Servir de garde-fou en live**
    *   Lorsqu’un trade est proposé, l’orchestrateur consulte la mémoire.
    *   Si le pattern n’existe pas ou est historiquement mauvais → REJET.

### Sous-Modules Clés

#### A. Replayer Historique (Market Replay Engine)
*   Rejoue les bougies dans l’ordre réel (walk-forward).
*   Injecte les données aux agents comme si on était en live.
*   *But* : éviter le biais “look-ahead”.

#### B. Simulateur d’Exécution (Execution Simulator)
*   Simule : spread, slippage, stop loss / take profit.
*   *Impact* : un pattern est validé uniquement si ses résultats restent positifs après coûts.

#### C. Pattern Builder (Constructeur de Patterns)
*   Transforme les outputs des agents en “signature de marché”.
*   Exemple de signature :
    *   `SMA slope H4 > 0`
    *   `MACD histogram H1 > 0`
    *   `Stoch M15 < 20 puis cross up`
    *   `Candle M15 = engulfing bullish`

#### D. Market Regime Classifier (Régimes de Marché)
*   Classe les contextes :
    *   Trend / Range
    *   Volatilité faible / moyenne / extrême
    *   Sessions (Asie / Londres / NY)
*   *But* : un pattern n’a pas la même valeur selon le régime.

#### E. Performance Analyzer (Statistiques & Ratios)
*   Calcule les métriques de robustesse :
    *   Winrate, Expectancy, Profit Factor
    *   Max Drawdown, Sharpe Ratio, Sortino Ratio
*   *Impact* : un pattern est accepté uniquement s’il est stable et robuste.

#### F. Market Memory Store (Stockage des Patterns)
*   Enregistre dans la base : le pattern, sa fréquence, son taux de réussite, ses retours moyens.
*   *But* : rendre cette mémoire consultable en live.

### Utilisation en Live : Motif de Rejet
Lorsque l’orchestrateur veut envoyer un ordre :
1.  Il construit un snapshot multi-agents.
2.  Il interroge le Backtesting Engine : “Ce snapshot correspond-il à un pattern validé ?”
3.  Le Backtesting Engine renvoie : `MATCH_STRONG` / `MATCH_WEAK` / `NO_MATCH` avec les stats associées.

---

## 6. 🤖 Policy Agent (IA Gouvernance)

**Rôle** : L'analyste Senior qui valide le travail du Junior (L'Orchestrateur).

### Fonctionnement
Il reçoit un **Prompt Structuré** (JSON) contenant :
*   L'actif et la direction proposée (ex: "BUY BTCUSD").
*   Le résumé technique (ex: "Tendance H4 Haufière, Breakout confirmée").
*   Le contexte de risque (ex: "Volatilité faible").

**Sortie attendue de l'IA** :
*   `Decision`: "APPROVED" ou "REJECTED".
*   `Reasoning`: Une phrase expliquant pourquoi. (Ex: "Rejeté car nous sommes à 2h d'une annonce économique majeure (NFP)").

---

## 7. 🔌 Execution Gateway

**Rôle** : Passer l'ordre purement et simplement.

### Gestion du Cycle de Vie d'un Ordre
1.  **NEW** : Ordre créé par l'orchestrateur.
2.  **PENDING** : Envoyé au broker, attente d'accusé de réception.
3.  **OPEN** : Position ouverte sur le marché.
4.  **MANAGING** : Gestion du trade (Breakeven, Trailing Stop).
5.  **CLOSED** : Position fermée (TP/SL touché).

### Mécanisme de "Retry"
Si le broker rejette l'ordre (ex: "Requote"), le Gateway réessaie 3 fois avec une déviation acceptée (Slippage) avant d'abandonner et d'alerter l'admin.

---

## 8. Infrastructure & Flux de Données

Le système repose sur deux boucles principales :

1.  **La Boucle Rapide (Fast Loop)** - *Toutes les secondes*
    *   Ingestion des prix -> Mise à jour du Cache (Redis) -> Vérification des Stops/TP.

2.  **La Boucle Lente (Signal Loop)** - *À chaque clôture de bougie (ex: M15)*
    *   Calcul des indicateurs -> Stockage DB -> Scoring Orchestrateur -> Décision d'entrée.

Cette séparation garantit que le système reste réactif pour fermer une position (sécurité) même s'il est occupé à calculer des signaux complexes.
