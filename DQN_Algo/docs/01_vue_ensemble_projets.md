# 📊 Vue d'Ensemble — Projets DQN_Algo

> **Date d'analyse :** 2 mars 2026
> **Analyste :** Antigravity AI
> **Dossier source :** `DQN_Algo/`

---

## Résumé Exécutif

Le dossier `DQN_Algo` contient **deux projets distincts** basés sur le **Deep Q-Network (DQN)**, un algorithme d'apprentissage par renforcement (Reinforcement Learning) popularisé par DeepMind en 2015. Ces deux projets représentent deux niveaux de spécialisation :

| Caractéristique          | `DQN-tensorflow-master`               | `Forex-DQN-master`                 |
| ------------------------- | --------------------------------------- | ------------------------------------ |
| **Objectif**        | Jouer à des jeux Atari (généraliste) | Trading Forex automatisé            |
| **Domaine**         | Jeux vidéo / OpenAI Gym                | Finance / Marché des changes        |
| **Type d'état**    | Images (pixels 84×84)                  | Prix OHLC + features temporels       |
| **Réseau**         | CNN profond (3 conv layers)             | MLP simple (1 hidden layer)          |
| **Actions**         | N actions (dépend du jeu)              | 4 actions : BUY, SELL, STOP, CLOSE   |
| **Complexité**     | Élevée                                | Intermédiaire                       |
| **Stack technique** | TensorFlow 0.12 + OpenAI Gym            | TensorFlow + JSON candles            |
| **Lignes de code**  | ~900                                    | ~600                                 |
| **Maintenance**     | Active (originelle)                     | NOT MAINTAINED (marqué dans README) |

---

## Qu'est-ce que le DQN ?

Le **Deep Q-Network** combine deux concepts :

1. **Q-Learning** : algorithme de RL qui apprend la valeur (Q-value) de chaque action dans chaque état
2. **Deep Learning** : réseaux de neurones pour approximer la fonction Q (trop complexe à calculer exactement)

### Équation de Bellman (fondement théorique)

```
Q(s, a) ← r + γ · max_a'[Q(s', a')]
```

- `s` = état courant
- `a` = action prise
- `r` = récompense reçue
- `γ` = facteur de discount (0 < γ < 1)
- `s'` = état suivant

---

## Flux DQN Général

```mermaid
flowchart TD
    A[🌍 Environnement] -->|état s_t| B[Agent DQN]
    B -->|ε-greedy| C{Random?}
    C -->|oui ε%| D[Action Aléatoire]
    C -->|non 1-ε%| E[Réseau Q → argmax]
    D --> F[Action a_t]
    E --> F
    F -->|applique action| A
    A -->|récompense r_t + état s_t+1| G[Replay Memory]
    G -->|mini-batch 32| H[Calcul Target Q]
    H -->|r + γ·max Q'| I[Loss = MSE]
    I -->|backprop| J[Mise à jour Réseau Q]
    J -->|copie périodique| K[Réseau Cible]
    K --> H
```

---

## Innovations Clés Implémentées

### 1. Experience Replay (Mémoire d'Expérience)

```mermaid
flowchart LR
    A[Expérience s,a,r,s'] -->|stocke| B[(Ring Buffer\nN= 100K-1.5M)]
    B -->|sample aléatoire| C[Mini-Batch 32]
    C --> D[Entraînement]
  
    style B fill:#2d4a8a,color:#fff
    style C fill:#8a2d2d,color:#fff
```

**Pourquoi ?** Casse les corrélations temporelles entre expériences consécutives → stabilité d'entraînement.

### 2. Target Network (Réseau Cible)

```mermaid
flowchart TD
    A[Réseau Eval Q] -->|copie tous N pas| B[Réseau Cible Q']
    A -->|calcule Q actuel| C[Loss]
    B -->|calcule Q target| C
    C -->|gradient| A
    B -.->|figé pendant N pas| B

    style B fill:#4a8a2d,color:#fff
```

**Pourquoi ?** Évite que la cible bouge en même temps que l'approximation → entraînement plus stable.

---

## Comparaison Architecturale

```mermaid
graph TB
    subgraph DQN_TF["🎮 DQN-tensorflow-master"]
        A1[Input: Image 84×84×4frames] --> B1[Conv2D 32 filtres 8×8]
        B1 --> C1[Conv2D 64 filtres 4×4]
        C1 --> D1[Conv2D 64 filtres 3×3]
        D1 --> E1[Flatten]
        E1 --> F1[Dense 512]
        F1 --> G1[Q-Values N actions]
      
        H1[Optionnel: Dueling] -.-> F1
        I1[Optionnel: Double Q] -.-> G1
    end
  
    subgraph Forex_DQN["💱 Forex-DQN-master"]
        A2[Input: OHLC × count candles] --> B2[Dense 60 ReLU]
        B2 --> C2[Q-Values 4 actions]
        C2 --> D2[BUY / SELL / STOP / CLOSE]
    end
```

---

## Structure des Fichiers

### DQN-tensorflow-master

```
DQN-tensorflow-master/
├── main.py              ← Point d'entrée, flags CLI
├── config.py            ← Hyperparamètres (AgentConfig, EnvironmentConfig)
└── dqn/
    ├── agent.py         ← Cœur: train(), predict(), observe(), build_dqn()
    ├── environment.py   ← Wrapper OpenAI Gym
    ├── replay_memory.py ← Ring buffer pour l'experience replay
    ├── history.py       ← Buffer des N derniers frames
    ├── ops.py           ← conv2d(), linear(), clipped_error()
    ├── base.py          ← BaseModel (save/load checkpoints)
    └── utils.py         ← Utilitaires (rgb2gray, imresize, pkl)
```

### Forex-DQN-master

```mermaid
Forex-DQN-master/
├── README.md
├── requirements.txt
└── train/
    ├── index.py         ← Point d'entrée, parsing CLI, chargement données
    ├── RLBrain.py       ← Cœur: DeepNetwork, buildNet(), train(), learn()
    ├── account.py       ← Simulation compte de trading (balance, P&L)
    ├── forex.py         ← Accès aux données de prix (OHLC par date)
    ├── dataPicker.py    ← Extraction features depuis JSON candles
    ├── config-tmpl.py   ← Template de configuration hyperparamètres
    ├── constants.py     ← BUY=0, SELL=1, STOP=2, CLOSE=3
    └── helper.py        ← Utilitaires (mkdir, getUTCTimeStr, ...)
  
candles/
    ├── 2017-01-01.json  ← Données OHLC EUR/USD semaine 1
    └── 2017-01-08.json  ← Données OHLC EUR/USD semaine 2
```

---

## Limites Communes Identifiées

| Limite                                 | Description                        | Impact                          |
| -------------------------------------- | ---------------------------------- | ------------------------------- |
| **TF v0.12 / v1.x**              | API dépréciée, incompatible TF2 | 🔴 Critique — ne tourne plus   |
| **Pas de gestion du risque**     | Aucun stop-loss dynamique          | 🔴 Critique pour le trading     |
| **Données limitées**           | 2 semaines EUR/USD (2017)          | 🔴 Critique — surapprentissage |
| **Pas de frais de transaction**  | Spread, commission ignorés        | 🟠 Élevé                      |
| **Pas de normalisation**         | Prix bruts non normalisés         | 🟠 Élevé                      |
| **Architecture simple**          | 1 couche cachée seulement         | 🟡 Moyen                        |
| **Pas de multidevise**           | Une seule paire tradée            | 🟡 Moyen                        |
| **Pas de backtesting rigoureux** | Pas de métriques Sharpe/Drawdown  | 🟡 Moyen                        |

---

## Conclusion

Ces deux projets constituent une **base solide d'apprentissage** pour comprendre comment le DQN peut être adapté au trading financier. Cependant, pour une application aux marchés **Crypto et Forex actuels (2025-2026)**, des améliorations majeures sont nécessaires sur :

- La modernisation du stack technique (TF2 → PyTorch)
- La richesse des données et features
- La robustesse de la gestion du risque
- La vitesse d'exécution (latence intraday)

> 📌 **Voir les documents d'amélioration :** `04_analyse_faiblesses.md`, `05_ameliorations_crypto.md`, `06_ameliorations_forex.md`
