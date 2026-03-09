# ⚙️ Execution Engine

> **Module de Référence** : `src/execution_engine`

## 1. Vue d'Ensemble

L'Execution Engine est le bras armé du système. Il est responsable de la transformation des *intentions* de trading (OrderRequests) en *réalités* de marché (Positions), tout en gérant les aléas de la connexion broker.

### 🛑 Responsabilités

* **CE QU'IL FAIT** :
  * Traduit le format d'ordre interne vers l'API spécifique du Broker (MT5, Binance API, FIX).
  * Gère le cycle de vie de l'ordre (Retries, Timeouts).
  * Surveille les positions ouvertes (Trailing Stops, Breakeven).
  * Synchronise le portefeuille (Balance, Equity) vers le Feature Store.
* **CE QU'IL NE FAIT PAS** :
  * Il ne décide JAMAIS d'ouvrir ou fermer un trade de sa propre initiative. Il obéit aveuglément à l'Orchestrateur (sauf sécurité critique).

---

## 2. Gestion des Ordres & Sécurité

### Le Cycle de Vie "Robustesse"

Un ordre n'est pas un événement ponctuel ("Fire and Forget"), c'est un processus surveillé.

1. **Submission** : Réception de l'ordre de l'Orchestrateur.
2. **Validation Locale** : Vérification ultime (Prix > 0, Volume > MinVolume).
3. **Transmission** : Envoi au Broker.
4. **Ack/Nack Handling** :
   * *Succès* : Enregistrement du `TicketID` broker.
   * *Rejet (Slippage/Requote)* : Tentative de ré-envoi (Max 3 retries avec ajustement du slippage).
   * *Erreur Critique (Fonds insuffisants)* : Annulation et Alerte Admin.

### Circuit Breaker (Coupe-circuit)

Si le module détecte plus de `N` erreurs consécutives ou une latence anormale (> 2000ms) sur l'API Broker, il active le **Circuit Breaker** :

* Rejet automatique de tous les nouveaux ordres.
* Notification d'urgence (Slack/Email).
* Tentative de reconnexion progressive.

---

## 3. Position Management

Une fois la position ouverte, l'Execution Engine prend le relais pour la "Tactique" (Micro-gestion).

* **Trailing Stop Local** : Si le broker ne supporte pas le Trailing Stop natif, ce module surveille le prix tick par tick et déplace le SL dynamiquement.
* **Breakeven** : Déplace le SL au point d'entrée dès que le profit dépasse `X R` (Risk Unit), sécurisant le trade.

---

## 4. Interfaces & Adapters

Le code est agnostique du broker grâce au simple pattern 

* `MT5Adapter` : Implémentation pour MetaTrader 5 (Windows).
* `BinanceAdapter` : Implémentation pour Binance Spot/Futures.

Cela permet de changer de broker en changeant une seule ligne de configuration, sans toucher à la logique de l'orchestrateur.
