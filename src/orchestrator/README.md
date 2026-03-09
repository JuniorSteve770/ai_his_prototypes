# 🧠 Orchestrator
> **Module de Référence** : `src/orchestrator`

## 1. Vue d'Ensemble

L'Orchestrateur est le chef d'orchestre du système. Il fusionne les signaux techniques, les contraintes de risque et les directives IA pour prendre la décision finale d'investissement. C'est le seul module autorisé à créer un ordre.

### 🛑 Responsabilités
*   **CE QU'IL FAIT** :
    *   Synchronise le cycle de décision (ex: à chaque clôture H1).
    *   Interroge le Feature Store pour obtenir le "State" du marché.
    *   Applique la logique de Scoring multi-agents.
    *   Consulte le Risk Engine pour validation.
    *   Consulte le Policy Agent (IA) pour gouvernance.
    *   Envoie l'ordre à l'Execution Engine.
*   **CE QU'IL NE FAIT PAS** :
    *   Ne calcule pas d'indicateurs.
    *   Ne gère pas la connexion broker.

---

## 2. Pipeline de Décision (Workflow)

Chaque cycle de décision suit rigoureusement ces étapes :

1.  **Event Trigger** : Nouvelle bougie H1 détectée.
2.  **State Reconstruction** : Récupération de l'état complet (Technique + Sentiment).
3.  **Pre-Filtering** : Exclusion des actifs "Risk-Rejected" (via Risk Engine).
4.  **Scoring** : Calcul du score pondéré (Voir Section 3).
5.  **AI Governance** : Si Score > Seuil, envoi du contexte au Policy Agent pour "Approval".
6.  **Allocation** : Si Approuvé, calcul de la taille (via Risk Engine).
7.  **Order Generation** : Création de l'objet `OrderRequest` et envoi.

---

## 3. Logique de Scoring

Le scoring n'est pas une simple addition, c'est une pondération dynamique configurée dans `configs/strategies/scoring.yaml`.

*   **Poids par Timeframe** :
    *   H4 (Tendance de fond) : 50% du score.
    *   H1 (Signal intermédiaire) : 30% du score.
    *   M15 (Timing d'entrée) : 20% du score.

*   **Matrice de Confluence** :
    *   Un signal n'est valide que si `Score > 70/100`.
    *   Si `H4 = Bearish` et `H1 = Bullish` (Contradiction) -> Le score s'effondre (Pénalité de cohérence).

---

## 4. Idempotence & Sécurité Opérationnelle

L'orchestrateur est critique. Il ne doit **JAMAIS** passer deux fois le même ordre par erreur.

### Mécanisme de Hash de Décision
Avant d'envoyer un ordre, l'orchestrateur génère un **Decision Hash** unique :
`HASH = SHA256(Asset + Timeframe + CandleTimestamp + StrategyVersion)`

*   Il vérifie en base si ce Hash existe déjà.
*   S'il existe : **ABORT** (Ordre déjà traité).
*   S'il n'existe pas : **PROCEED** et enregistrement du Hash.

Ce mécanisme garantit que même si le conteneur redémarre en boucle, il ne spammera pas le broker.

---

## 5. Interfaces Entrantes/Sortantes

**Input (Depuis Feature Store)** :
Standardized Feature Vector (JSON).

**Output (Vers Execution Engine)** :
Objet `OrderRequest` standardisé :
```json
{
  "request_id": "uuid-v4",
  "symbol": "BTCUSD",
  "direction": "SELL",
  "order_type": "MARKET",
  "volume": 0.12,
  "stop_loss": 51200.50,
  "take_profit": 48500.00,
  "decision_hash": "a1b2c3d4...",
  "reason": "Strategy V2.1: Bearish Engulfing H4 + Risk Approved"
}
```
