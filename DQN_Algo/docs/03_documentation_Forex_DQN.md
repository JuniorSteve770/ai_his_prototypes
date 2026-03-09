# 💱 Documentation — Forex-DQN-master

> **Statut du projet :** ⚠️ NOT MAINTAINED (mentionné dans README)  
> **Stack :** TensorFlow 1.x + JSON candles data  
> **Marché ciblé :** Forex (EUR/USD)  
> **Données disponibles :** 2 semaines (Jan 2017)

---

## 1. Vue d'Ensemble du Projet

Ce projet adapte le DQN au **trading automatisé sur le marché Forex**. Contrairement au projet TF général (qui observe des pixels), ce projet observe des **données OHLC** (Open, High, Low, Close) de bougies financières et prend des décisions de trading réelles : ouvrir une position, la fermer, ou ne rien faire.

### Concept Central : Trading par Renforcement

```mermaid
flowchart LR
    A[Agent RL] -->|observe| B[État du marché\nOHLC × N bougies]
    A -->|envoie| C{Action}
    C -->|BUY=0| D[Ouvre position longue]
    C -->|SELL=1| D2[Ouvre position courte]
    C -->|STOP=2| E[Rien faire]
    C -->|CLOSE=3| F[Ferme position ouverte]
    D --> G[Compte de trading\nBalance + P&L]
    D2 --> G
    E --> G
    F --> G
    G -->|récompense| A
```

---

## 2. Architecture Globale — Flowchart

```mermaid
flowchart TD
    START([▶ python3 train/index.py]) --> CONFIG[Charger getConfig\nconfig-tmpl.py / config.py]
    CONFIG --> OPTS[Parse options CLI\n-c -d -l -o -t]
    OPTS --> MKDIR[Créer répertoires\ndata/dir/history/]
    MKDIR --> DATES[Générer liste de dates\ndateStart → dateEnd]
    DATES --> READ[readData\nLire fichiers JSON candles]
    READ --> FOREX[Créer objet Forex\nmidPriceMap + count]
    FOREX --> RL[Créer DeepNetwork\nforex + dates + featureNum + config]
    RL --> BUILD[buildNet\nConstruit réseaux TF]
    BUILD --> TRAIN_MODE{isTrain?}
    TRAIN_MODE -->|True| TRAIN[RL.train\nBoucle épisodes]
    TRAIN_MODE -->|False| TEST[RL.train\nTest avec epsilon=1]
```

---

## 3. Modules Détaillés

### 3.1 `index.py` — Orchestrateur Principal

```mermaid
flowchart TD
    A[index.py] --> B[Lire config\ngetConfig]
    A --> C[Parser argv\ngetopt]
    A --> D[readData\nJSON → numpy arrays]
    D --> E[Pour chaque date\nOuvrir candles/YYYYMMDD.json]
    E --> F[dataPicker\nExtraire OHLC + timestamp]
    F --> G[midPriceMap dict\ndate → np.array]
    G --> H[Créer Forex obj]
    H --> I[Créer DeepNetwork]
    I --> J[RL.train]
```

---

### 3.2 `dataPicker.py` — Extraction de Features

```mermaid
flowchart TD
    A[Candle JSON\ndata object] --> B{dataType == mid?}
    B -->|oui| C{data complete?}
    C -->|oui| D[Extraire OHLC\nmid.o, mid.h, mid.l, mid.c]
    C -->|non| E[4 zéros 0,0,0,0]
    D --> F[np.concatenate\nOHLC + complete_flag + timestamp_ms]
    E --> F
    F --> G[Array: 6 éléments\npar bougie]
    
    H[featureNum = 6 - 2 = 4\nOHLC seulement sans flag et ts] -.-> G
```

**Feature vector pour `count=3` bougies :**
```
[O1, H1, L1, C1, O2, H2, L2, C2, O3, H3, L3, C3]
→ n_features = 4 × 3 = 12
```

---

### 3.3 `forex.py` — Accès aux Données de Prix

```mermaid
flowchart TD
    A[Forex object\nmidPriceMap, count] --> B[setDate date]
    B --> C[Charger array date\nmidPriceArr]
    
    D[getTime] --> E[startTime = dernier timestamp\n+ 5min × count]
    D --> F[endTime = startTime\n+ 5 jours en ms]
    
    G[getPrice time] --> H[Avancer le pointeur ptr\njusqu'au bon timestamp]
    H --> I[observation = reshape\nOHLC des count bougies suivantes]
    I --> J[price = midPriceArr ptr 0\nprix d'ouverture]
    J --> K[Retourner price, observation]
```

---

### 3.4 `account.py` — Simulation du Compte de Trading

```mermaid
flowchart TD
    subgraph INIT["Initialisation"]
        A[Account\nleverage=50\nbalance=100,000\nposition=0\nunits=0]
    end
    
    subgraph ORDER["order price, action, time"]
        B{Type action?} 
        B -->|BUY| C[posNeg = +1]
        B -->|SELL| D[posNeg = -1]
        C --> E[units = balance × leverage / price]
        D --> E
        E --> F[position += units × price × posNeg\nMise à jour prix moyen]
        F --> G[Retourner reward = 0]
    end
    
    subgraph CLOSE["closePosition price, time"]
        H{units > 0?}
        H -->|LONG| I["P&L = price - avgPrice × units"]
        H -->|SHORT| J["P&L = avgPrice - price × abs units"]
        I --> K[balance += P&L\nReset position, units, price]
        J --> K
        K --> L["Retourner P&L% = pl × 100 / balance_avant"]
    end
    
    subgraph STOP["stop"]
        M[Retourner reward = 0\nNe fait rien]
    end
```

**Calcul du levier :**
```
units = balance × leverage / price
Ex: 100,000 × 50 / 1.06 = ~4,716,981 unités EUR/USD
```

---

### 3.5 `RLBrain.py` — Cerveau RL (DeepNetwork)

#### Architecture du Réseau

```mermaid
flowchart TD
    subgraph INPUT["📥 Input"]
        A[État s\nn_features = OHLC × count\nex: 12 features si count=3]
    end
    
    subgraph EVAL["🧠 Eval Net"]
        B[Dense L1\nl1_dim=60 neurones\nReLU]
        C[Dense Lout\n4 Q-values\nlinéaire]
    end
    
    subgraph TARGET["🎯 Target Net"]
        D[Dense L1\n60 neurones\nmêmes dimensions]
        E[Dense Lout\n4 Q-values]
    end
    
    subgraph OUTPUT["📤 Actions"]
        F[Q BUY]
        G[Q SELL]
        H[Q STOP]
        I[Q CLOSE]
    end
    
    A --> B --> C
    A --> D --> E
    C --> F
    C --> G
    C --> H
    C --> I
    
    EVAL -->|copy params\ntoutes replace_target_iter\n=30000 étapes| TARGET
    
    style EVAL fill:#1a3a5c,color:#fff
    style TARGET fill:#3a1a1a,color:#fff
```

---

### 3.6 Boucle d'Entraînement Complète

```mermaid
flowchart TD
    START([Début train]) --> EPISODES{episode < episodes\nmax=10M}
    EPISODES -->|non| END([Fin])
    
    EPISODES -->|oui| SUB_TRAIN[subTrain isTrain=True\nAvec ε-greedy]
    SUB_TRAIN --> RESULT_EP[epsilonBalance]
    RESULT_EP --> REAL_RUN[subTrain isTrain=False\nSans ε greedy = réel]
    REAL_RUN --> REAL_BAL[realBalance]
    REAL_BAL --> FINISH[finishEpisode\nLog + Save]
    FINISH --> EPISODES
```

#### Détail de `subTrain`

```mermaid
flowchart TD
    A[Créer Account\nbalance=100,000] --> B[Pour chaque date]
    B --> C[forex.setDate date]
    C --> D[Obtenir startTime, endTime]
    D --> E[price, state = getPrice startTime]
    E --> F{time in startTime..endTime\nstep=interval 5min}
    
    F -->|oui| G[chooseAction state, isTrain]
    G --> H{action?}
    H -->|BUY ou SELL| I[account.order\nrécompense = 0]
    H -->|CLOSE| J[account.closePosition\nrécompense = P&L%]
    H -->|STOP| K[account.stop\nrécompense = 0]
    I --> L[price, state_ = getPrice t+interval]
    J --> L
    K --> L
    L --> M[storeTransition\ns,a,r,s_ en mémoire]
    M -->|isTrain et step % learn_period| N[learn]
    N --> F
    F -->|non| O[Retourner account.balance]
```

---

### 3.7 Mécanisme d'Apprentissage (`learn`)

```mermaid
flowchart TD
    A[learn] --> B{step % replace_iter == 0?}
    B -->|oui| C[replaceTargetParams\ncopier eval→target]
    B -->|non| D[Continuer]
    C --> D
    
    D --> E[Sampler batch_size=32\n depuis memory aléatoirement]
    
    E --> F[Évaluer\nq_next = target_net s_\nq_eval = eval_net s]
    
    F --> G[q_target = q_eval.copy]
    G --> H["q_target[i][a_i] = r_i + γ · max(q_next_i)"]
    H --> I[Calculer loss\nMSE q_target vs q_eval]
    I --> J[RMSProp minimiser loss]
    J --> K[Incrémenter epsilon\nvers e_greedy_max=1.0]
```

---

### 3.8 Politique ε-greedy (`chooseAction`)

```mermaid
flowchart TD
    A[chooseAction observation, isTrain] --> B{isTrain?}
    B -->|non test| C[q_eval forward pass\naction = argmax Q]
    B -->|oui| D{step < 0 ou\nrandom >= epsilon?}
    D -->|exploration| E[Action aléatoire\nrandint 0,3]
    D -->|exploitation| F[q_eval forward pass\naction = argmax Q]
    C --> G[Retourner action]
    E --> G
    F --> G
    
    H["ε incrémente de 0.000001\nà chaque step de learn\njusqu'à e_greedy_max=1.0"] -.-> D
```

> ⚠️ **Note :** L'epsilon monte de 0 → 1 (contrairement au DQN classique où il descend). Ici ε=1 signifie **exploitation maximale**, ce qui est inversé par rapport à la convention standard.

---

## 4. Format des Données — Candles JSON

```json
{
  "candles": [
    {
      "time": "2017-01-01T21:00:00.000000000Z",
      "mid": {
        "o": "1.05179",
        "h": "1.05243", 
        "l": "1.05140",
        "c": "1.05202"
      },
      "complete": true
    }
  ]
}
```

**Pipeline de traitement :**
```mermaid
flowchart LR
    A[JSON File\ncandles/Date.json] -->|json.load| B[Python Dict]
    B -->|dataPicker| C[Array N×6\nO,H,L,C,complete,ts]
    C -->|midPriceMap| D[Dict date→array]
    D -->|forex.getPrice| E[observation 1D\ncount×4 features]
    E -->|DeepNetwork| F[Q-values 4 actions]
```

---

## 5. Configuration des Hyperparamètres (`config-tmpl.py`)

| Paramètre | Valeur | Description |
|---|---|---|
| `count` | 3 | Nombre de bougies dans l'état |
| `interval` | 300,000 ms | Intervalle temporel (5 min) |
| `episodes` | 10,000,000 | Nombre d'épisodes |
| `learning_rate` | 0.9 | Taux d'apprentissage (très élevé!) |
| `reward_decay` (γ) | 0.9 | Facteur de discount |
| `replace_target_iter` | 30,000 | Fréquence copie eval→target |
| `memory_size` | 1,500,000 | Taille ring buffer |
| `batch_size` | 32 | Taille mini-batch |
| `e_greedy_increment` | 0.000001 | Vitesse d'augmentation ε |
| `l1_dim` | 60 | Neurones couche cachée |
| `dateStart` | 20170101 | Début données d'entraînement |
| `dateEnd` | 20170101 | Fin données d'entraînement |

---

## 6. Points Forts / Points Faibles

### ✅ Points Forts
- **Adapté au Forex** : actions concrètes de trading (BUY/SELL/CLOSE/STOP)
- **Simulation de compte réaliste** : leverage, P&L, balance
- **Monitoring TensorBoard** : balance ε-greedy vs balance réelle
- **Architecture modulaire** : séparation claire Forex/Account/Agent/Config

### ❌ Points Faibles Critiques
- **Données insuffisantes** : 2 semaines (Jan 2017) → risque de surapprentissage extrême
- **Pas de spread ni de commission** : résultats irréalistes (toute stratégie semble profitable)
- **Épsilon inversé** : convention non-standard portant à confusion
- **Learning rate = 0.9** : beaucoup trop élevé pour un RL stable
- **Pas de normalisation** : OHLC bruts (~1.05...) ; amplitudes très différentes selon les paires
- **Pas de stop-loss** : une seule position possible à la fois, pas de gestion du risque
- **TF1 seulement** : `tf.Session`, `tf.placeholder` dépréciés
- **Pas de multi-asset** : une seule paire EUR/USD

---

> 📌 **Voir le plan d'amélioration :** `06_ameliorations_forex.md`
