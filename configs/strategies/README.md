# 🎛️ Configs & Strategies
> **Module de Référence** : `configs/strategies`

## 1. Philosophie : Configuration as Code

Dans ce système, **la stratégie n'est pas codée en dur en Python**. Elle est définie dans des fichiers de configuration externes (YAML/JSON). Cela permet de :
*   Modifier les paramêtres (Péridodes SMA, Poids Score, Risque) sans toucher au code source.
*   Versionner les stratégies (Git) pour savoir exactement quelle config a tourné tel jour.
*   Charger dynamiquement de nouvelles stratégies sans redémarrer les conteneurs.

---

## 2. Structure des Fichiers

```text
configs/
├── system.yaml           # Configs infrastructure (DB host, Log levels...)
├── strategies/
│   ├── indicators.yaml   # Paramêtres des agents techniques (ex: SMA period)
│   ├── scoring.yaml      # Poids et seuils de l'orchestrateur
│   └── risk_policy.yaml  # Limites de risque (Max DD, Leverage)
└── assets/
    ├── forex_whitelist.yaml
    └── crypto_whitelist.yaml
```

### Exemple : `indicators.yaml`
```yaml
# Définition des paramètres standards pour les agents
sma:
  fast: 20
  slow: 50
  source: "close"

macd:
  fast: 12
  slow: 26
  signal: 9

timeframes:
  primary: "H4"
  secondary: ["H1", "D1"]
```

### Exemple : `scoring.yaml`
```yaml
# Poids pour le calcul du score final (Total 1.0)
weights:
  trend_h4: 0.4
  momentum_h1: 0.3
  pattern_m15: 0.3

thresholds:
  entry_min_score: 75
  exit_signal_score: 40
```

---

## 3. Versioning et Audit

L'Orchestrateur charge ces fichiers au démarrage.
Chaque ordre envoyé au marché contient dans ses métadonnées le **Hash (Checksum)** des fichiers de configuration utilisés.
Cela permet, 6 mois plus tard, de répondre à la question : *"Pourquoi le bot a-t-il acheté ici ?"* en retrouvant la configuration exacte de l'époque, même si elle a changé depuis.

---

## 4. Rechargement à Chaud (Hot Reload)

Un mécanisme de "Watchdog" surveille le dossier `configs/`. Si un fichier est modifié :
1.  Le système log l'événement "Configuration Changed".
2.  L'Orchestrateur met à jour ses variables internes pour le prochain cycle.
3.  Pas besoin de `docker-compose restart`.
