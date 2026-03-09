# 🛡️ Risk Engine
> **Module de Référence** : `src/risk_engine`

## 1. Vue d'Ensemble

Le Risk Engine est le service critique de sécurité ("Safety Layer"). Il agit comme un pare-feu indépendant qui peut opposer un véto à n'importe quelle transaction, quel que soit le signal technique.

### 🛑 Responsabilités
*   **CE QU'IL FAIT** :
    *   Calcule l'exposition globale du compte.
    *   Estime la volatilité actuelle (ATR) pour dimensionner les stops.
    *   Vérifie les corrélations inter-actifs pour éviter la surexposition.
    *   Valide que le trade respecte les limites de perte journalière (Daily Loss Limit).
*   **CE QU'IL NE FAIT PAS** :
    *   Il ne regarde pas la direction du marché (Hausse/Baisse).
    *   Il ne se soucie pas de la rentabilité potentielle.

---

## 2. API Interne & Interfaces

Le Risk Engine est conçu comme un micro-service consultable.

### Endpoint Principal : `check_risk(trade_request)`

**Entrée (Request)** :
```json
{
  "asset": "BTCUSD",
  "action": "BUY",
  "entry_price": 50000,
  "stop_loss": 49000
}
```

**Sortie (Response)** :
```json
{
  "allowed": true,
  "max_position_size": 0.5,
  "risk_per_trade_usd": 500,
  "warnings": ["High Volatility Regime"]
}
```
*Si `allowed` est `false`, l'orchestrateur a interdiction absolue de trader.*

---

## 3. Règles Métier de Risque

### A. Contrôle de Volatilité (Volatility Gate)
On refuse de trader si le marché est trop calme (Pas de mouvement) ou trop violent (Crash).
*   *Formule* : Si `Current_ATR(14)` > `3 * Average_ATR(30d)`, alors **NO_TRADE**.

### B. Matrice de Corrélation
*   **Objectif** : Ne pas parier deux fois sur la même chose.
*   **Logique** : Si j'ai déjà une position `LONG EURUSD`, et que je demande `LONG GBPUSD` :
    *   Le moteur vérifie la corrélation recent (Pearson sur 30j).
    *   Si Corr > 0.85, le trade est **REJETÉ** (Risque cumulé trop fort).

### C. Limites de Compte (Hard Limits)
*   **Max Daily Drawdown** : Si la perte latente + fermée du jour dépasse 2%, le Risk Engine passe en mode `DEFENSIVE` (taille de position / 2) ou `LOCKDOWN` (aucun nouveau trade).

---

## 4. Architecture Technique

Ce module est isolé dans son propre conteneur Docker `risk_engine` pour qu'il ne soit jamais impacté par un bug de l'orchestrateur.

*   **Entrées** :
    *   Positions ouvertes (depuis Broker/Execution).
    *   Historique des prix (depuis Feature Store pour calcul corrélations).
*   **Performance** :
    *   Les matrices de corrélation sont pré-calculées toutes les heures (Batch) et mises en cache (Redis) pour que la vérification en temps réel soit instantanée (< 10ms).

---

## 5. Configuration

Fichier : `configs/strategies/risk_policy.yaml`

```yaml
account:
  max_daily_risk_pct: 2.0
  risk_per_trade_pct: 0.5

filters:
  max_correlation: 0.85
  min_spread_liquidity: 1.5
```
