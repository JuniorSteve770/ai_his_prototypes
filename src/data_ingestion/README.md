# 📡 Data Ingestion & Feed Management
> **Module de Référence** : `src/data_ingestion`

## 1. Vue d'Ensemble

Ce module est le point d'entrée unique de toutes les données de marché. Il est responsable de la connexion aux courtiers (Brokers) et aux fournisseurs de données, de la normalisation des flux, et de leur transmission sécurisée au Feature Store.

### 🛑 Responsabilités
*   **CE QU'IL FAIT** :
    *   S'authentifie auprès des APIs externes (MT5, Binance, etc.).
    *   Transforme les données hétérogènes en format interne standard.
    *   Détecte les interruptions de flux (Heartbeat).
    *   Gère le "Backfill" (récupération d'historique manquant).
*   **CE QU'IL NE FAIT PAS** :
    *   Ne calcule aucun indicateur technique (c'est le rôle du `Feature Engine`).
    *   Ne stocke pas les données (c'est le rôle du `Feature Store`).

---

## 2. Architecture & Interfaces

### Flux de Données
```text
[External API] --> [Connectors] --> [Normalizer] --> [Validator] --> [Feature Store DB]
```

### Interfaces Sortantes (Output Schema)
Chaque "Tick" ou "Candle" ingéré doit respecter strictement ce schéma avant d'être persisté :

```json
{
  "asset": "EURUSD",
  "source": "MT5_Live",
  "timestamp_utc": "2023-10-27T10:00:00Z",
  "open": 1.05430,
  "high": 1.05450,
  "low": 1.05400,
  "close": 1.05410,
  "volume": 1250.0,
  "quality_flag": "OK"  // ou "RESTORED", "INTERPOLATED"
}
```

---

## 3. Composants Internes

### A. Connecteurs (`/connectors`)
Scripts Python spécialisés par fournisseur.
*   **`mt5_connector.py`** : Utilise `MetaTrader5` (Windows) pour le pull à haute fréquence.
*   **`ccxt_connector.py`** : (Optionnel) Pour les exchanges crypto via CCXT.

**Bonne Pratique** : Un connecteur doit toujours gérer ses propres exceptions de réseau et tenter une reconnexion automatique (Exponential Backoff).

### B. Normalisateur (`normalizer.py`)
Garantit que 1 "lot" sur le Forex et 1 "BTC" sur Binance sont traités avec la même précision décimale normalisée.
*   Standardisation des noms d'actifs (ex: `EURUSD.pro` -> `EURUSD`).
*   Conversion de toutes les dates en UTC strict.

### C. Détection de Trous (`gap_detector.py`)
Le système doit savoir si une bougie manque.
*   **Logique** : Si `new_timestamp - last_timestamp > shutdown_threshold`, on marque le système en état `DATA_GAP`.
*   **Action** : Déclenche un processus de "Backfill" immédiat avant de reprendre le live.

---

## 4. Règles de Robustesse

1.  **Idempotence** :
    *   Ingérer deux fois la même bougie ne doit pas créer de doublon en base. Utiliser `INSERT ON CONFLICT DO NOTHING` (SQL).
2.  **Fail-Fast** :
    *   Si le flux de données est corrompu (ex: prix = 0 ou null), le connecteur doit lever une alerte critique immédiatement et ne rien envoyer en base.
3.  **Santé (Health Check)** :
    *   Le module expose un fichier `/tmp/ingestion_heartbeat` touché à chaque tick. Docker utilise ce fichier pour vérifier si le service est vivant.

## 5. Guide d'Implémentation Rapide

```python
# Exemple de worker d'ingestion simplifié
def ingestion_loop():
    while running:
        try:
            raw_candles = mt5.get_candles("EURUSD", timeframe="M1")
            clean_candles = normalize(raw_candles)
            if validate(clean_candles):
                db.upsert(clean_candles)
                touch_heartbeat()
        except NetworkError:
            log.error("MT5 disconnect, retrying in 5s...")
            sleep(5)
```
