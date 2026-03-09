# 🎮 Documentation — DQN-tensorflow-master

> **Référence papier :** [Human-Level Control through Deep Reinforcement Learning](http://home.uchicago.edu/~arij/journalclub/papers/2015_Mnih_et_al.pdf) (DeepMind, 2015)  
> **Framework :** TensorFlow 0.12  
> **Environnement :** OpenAI Gym (Atari Breakout)

---

## 1. Vue d'Ensemble du Projet

Ce projet est une **implémentation TensorFlow du DQN original de DeepMind**. L'algorithme a été conçu pour apprendre à jouer à des jeux Atari au niveau humain en observant uniquement les pixels de l'écran — sans connaissance des règles du jeu.

### Variantes Supportées

| Variante | Description | Avantage |
|---|---|---|
| **DQN Standard** | Q-network CNN classique | Baseline stable |
| **Double DQN (DDQN)** | Deux réseaux pour séparer sélection et évaluation | Réduit surestimation Q |
| **Dueling DQN** | Sépare flux valeur d'état (V) et avantage (A) | Meilleure évaluation des états |
| **Dueling + Double** | Combinaison des deux | Meilleure performance globale |

---

## 2. Architecture — Flowchart Global

```mermaid
flowchart TD
    START([▶ Lancement main.py]) --> FLAGS[Parse flags CLI\nenv_name, model, use_gpu,\ndueling, double_q, is_train]
    FLAGS --> SESSION[Créer Session TF\navec allocation GPU]
    SESSION --> CONFIG[get_config FLAGS\n→ objet config]
    CONFIG --> ENV_TYPE{env_type?}
    ENV_TYPE -->|detail| GYM[GymEnvironment\naction_repeat=4]
    ENV_TYPE -->|simple| SGYM[SimpleGymEnvironment\naction_repeat=1]
    GYM --> AGENT[Créer Agent\nconfig + env + sess]
    SGYM --> AGENT
    AGENT --> BUILD[build_dqn\nConstruit les réseaux TF]
    BUILD --> MODE{is_train?}
    MODE -->|True| TRAIN[agent.train\nBoucle principale]
    MODE -->|False| PLAY[agent.play\nMode test]
```

---

## 3. Structure du Code — Module `dqn/`

### 3.1 Fichier `main.py` — Point d'Entrée

```mermaid
flowchart LR
    A[main.py] -->|importe| B[config.py\nget_config]
    A -->|importe| C[dqn/agent.py\nAgent]
    A -->|importe| D[dqn/environment.py\nGymEnvironment\nSimpleGymEnvironment]
    A --> E[Flags CLI TF\nenv_name, model, gpu,\ndueling, double_q, is_train]
```

**Paramètres CLI disponibles :**

| Flag | Défaut | Description |
|---|---|---|
| `--model` | `m1` | Type de modèle |
| `--env_name` | `Breakout-v0` | Environnement Gym |
| `--use_gpu` | `True` | Utiliser le GPU |
| `--gpu_fraction` | `1/1` | Fraction de GPU allouée |
| `--dueling` | `False` | Activer Dueling DQN |
| `--double_q` | `False` | Activer Double Q-learning |
| `--is_train` | `True` | Mode entraînement (vs test) |

---

### 3.2 Fichier `config.py` — Hyperparamètres

```mermaid
flowchart LR
    subgraph AGENT["AgentConfig"]
        A1["scale = 10000"]
        A2["max_step = 50000000"]
        A3["memory_size = 1000000"]
        A4["batch_size = 32"]
        A5["discount = 0.99"]
        A6["learning_rate = 0.00025"]
        A7["ep_start = 1.0 / ep_end = 0.1"]
        A8["history_length = 4"]
        A9["double_q = False / dueling = False"]
    end

    subgraph ENV["EnvironmentConfig"]
        B1["env_name = Breakout-v0"]
        B2["screen = 84x84"]
        B3["max_reward = 1.0 / min_reward = -1.0"]
    end

    subgraph DQN["DQNConfig hérite de AgentConfig + EnvironmentConfig"]
        C1["model = ''"]
    end

    subgraph M1["M1 hérite de DQNConfig"]
        D1["backend = tf"]
        D2["env_type = detail"]
        D3["action_repeat = 1"]
    end

    AGENT --> DQN
    ENV --> DQN
    DQN --> M1
```

---

### 3.3 Fichier `agent.py` — Architecture Réseau CNN

#### Construction du Réseau (`build_dqn`)

```mermaid
flowchart TD
    subgraph INPUT["📥 Input"]
        A[État s_t\n4 frames 84×84 pixels]
    end
    
    subgraph PRED["🧠 Prediction Network"]
        B[Conv2D L1\n32 filtres 8×8 stride 4\nReLU]
        C[Conv2D L2\n64 filtres 4×4 stride 2\nReLU]
        D[Conv2D L3\n64 filtres 3×3 stride 1\nReLU]
        E[Flatten]
        
        subgraph STANDARD["Mode Standard"]
            F[Dense L4\n512 neurones ReLU]
            G[Q-Values\nN actions]
        end
        
        subgraph DUELING["Mode Dueling"]
            H[Value Stream\n512 → 1\nV s]
            I[Advantage Stream\n512 → N actions\nA s,a]
            J["Q = V + A - mean(A)"]
        end
    end
    
    subgraph TARGET["🎯 Target Network"]
        K[Architecture identique\nmais poids figés\nmis à jour toutes les\ntarget_q_update_step étapes]
    end
    
    A --> B --> C --> D --> E
    E --> F --> G
    E --> H
    E --> I
    H --> J
    I --> J
    PRED -->|copie poids| TARGET

    style PRED fill:#1a3a5c,color:#fff
    style TARGET fill:#3a1a1a,color:#fff
    style DUELING fill:#1a4a1a,color:#fff
```

#### Optimizer et Loss

```mermaid
flowchart LR
    A[target_q_t\nBellman target] --> C[delta = target - q_acted]
    B[q_acted\nQ prédit pour action prise] --> C
    C --> D[clipped_error\nHuber Loss]
    D --> E[Loss = mean]
    E --> F[RMSProp\nlr=0.00025 momentum=0.95]
    F --> G[Mise à jour poids]
```

---

### 3.4 Boucle d'Entraînement (`train`)

```mermaid
flowchart TD
    START([Début train]) --> INIT[Initialiser compteurs\nnew_random_game]
    INIT --> HIST[Remplir history\nhistory_length=4 frames]
    HIST --> LOOP{step < max_step\n50M pas}
    
    LOOP --> PRED["1. Predict\npredict history.get"]
    PRED --> ACT["2. Act\nenv.act action"]
    ACT --> OBS["3. Observe\nobserve screen, reward, action, terminal"]
    OBS --> MEM[Stocker dans\nReplayMemory]
    MEM --> TERM{terminal?}
    TERM -->|oui| NEW[Nouvelle partie\nnew_random_game]
    TERM -->|non| FREQ{step %\ntrain_freq == 0?}
    NEW --> FREQ
    FREQ -->|oui| LEARN[q_learning_mini_batch]
    FREQ -->|non| UPDATE_T{step %\ntarget_update == 0?}
    LEARN --> UPDATE_T
    UPDATE_T -->|oui| COPY[update_target_q_network\ncopier poids → cible]
    UPDATE_T -->|non| TEST{step %\ntest_step == 0?}
    COPY --> TEST
    TEST -->|oui| LOG[Logger métriques\nTensorBoard\nSauvegarder modèle]
    TEST -->|non| LOOP
    LOG --> LOOP
    
    style PRED fill:#1a3a5c,color:#fff
    style LEARN fill:#3a1a1a,color:#fff
    style COPY fill:#1a4a1a,color:#fff
```

---

### 3.5 Politique ε-greedy (`predict`)

```mermaid
flowchart TD
    A[predict state] --> B[Calculer ε courant]
    B --> C{random < ε?}
    C -->|oui exploration| D[Action aléatoire\nrandrange 0, n_actions]
    C -->|non exploitation| E[Forward pass CNN\narctan Q s_t]
    E --> F[Action avec max Q]
    D --> G[Retourner action]
    F --> G
    
    H["ε décroît de 1.0 → 0.1\nlinéairement sur ep_end_t=1M pas"]
    B -.-> H
```

---

### 3.6 Experience Replay (`replay_memory.py`)

```mermaid
flowchart TD
    subgraph MEM["💾 Ring Buffer — ReplayMemory"]
        A[actions array\nN=1M]
        B[rewards array\nN=1M]
        C[screens array\nN×84×84]
        D[terminals array\nN=1M bool]
        E[current pointer\ncirculaire]
    end
    
    F[Nouvelle expérience\nscreen, reward, action, terminal] -->|add| MEM
    
    G[sample\nbatch_size=32] --> H{count > history_length?}
    H -->|oui| I[Tirage aléatoire\n32 indices valides]
    I --> J[prestates + poststates\n4 frames chacun]
    J --> K[Retourner\ns_t, a, r, s_t+1, terminal]
    H -->|non| L[Skip — pas assez de données]
```

---

### 3.7 Flux `q_learning_mini_batch`

```mermaid
flowchart TD
    A[Sampler 32 transitions\nfrom ReplayMemory] --> B{double_q?}
    
    B -->|Non DQN Standard| C[q_t1 = target_net s_t1\ntarget = r + γ·max Q_t1]
    B -->|Oui Double DQN| D[pred_action = eval_net s_t1\nq_val = target_net s_t1 pred_a\ntarget = r + γ·Q_target pred_a]
    
    C --> E[target_q_t calculé]
    D --> E
    
    E --> F[Calcul delta\ntarget - q_acted]
    F --> G[Huber Loss\nclipped_error]
    G --> H[RMSProp backprop]
    H --> I[Update poids\n+ log TensorBoard]
```

---

## 4. Environnement (`environment.py`)

```mermaid
flowchart TD
    subgraph GYM["GymEnvironment"]
        A[new_random_game] --> B[reset env]
        B --> C[1 à 30 pas aléatoires]
        C --> D[Retourner état initial]
        
        E[act action] --> F[Répéter action\naction_repeat=4 fois]
        F --> G[Cumuler récompenses]
        G --> H{Vie perdue?}
        H -->|oui training| I[Reward -= 1\nterminal = True]
        H -->|non| J[Render si display]
        I --> J
        J --> K[Retourner screen, reward, terminal]
        
        L[screen property] --> M[rgb2gray pixels\n÷ 255\nredimensionner 84×84]
    end
```

---

## 5. Métriques Suivies (TensorBoard)

| Métrique | Description |
|---|---|
| `average.reward` | Récompense moyenne par step |
| `average.loss` | Perte moyenne Huber |
| `average.q` | Valeur Q moyenne |
| `episode.avg_reward` | Récompense moyenne par épisode |
| `episode.max_reward` | Meilleure récompense par épisode |
| `episode.num_of_game` | Nombre de parties jouées |
| `training.learning_rate` | LR avec decay exponentiel |

---

## 6. Points Forts / Points Faibles

### ✅ Points Forts
- Implémentation fidèle du papier DeepMind original
- Support de 3 variantes (standard, Dueling, Double)
- Bonne gestion des checkpoints (save/load)
- Monitoring TensorBoard complet

### ❌ Points Faibles (Contexte Financier)
- **Conçu pour des pixels** → pas directement adaptable au trading sans refonte majeure
- **TensorFlow 0.12** → API obsolète (2016), incompatible avec TF2+
- **Environnement Gym Atari** → aucune notion de prix, spread, ou liquidité
- **Pas de normalisation** des états (les pixels sont normalisés /255, mais les prix bruts ne le seraient pas)
- **Epsilon-greedy** : stratégie d'exploration trop basique pour les marchés financiers non-stationnaires

---

## 7. Comment Lancer

```bash
# Entraînement standard
python main.py --env_name=Breakout-v0 --is_train=True

# Avec Dueling + Double Q
python main.py --env_name=Breakout-v0 --is_train=True --dueling=True --double_q=True

# Mode test
python main.py --is_train=False

# Sur CPU seulement
python main.py --use_gpu=False --is_train=True
```

---

> 📌 **Note :** Ce projet nécessite TensorFlow 0.12 et Python 2.7/3.3+. Il n'est **pas compatible** avec les versions modernes de TensorFlow (2.x) sans modifications importantes de l'API (`tf.app`, `tf.flags`, `tf.Session`, etc. ont été supprimés).
