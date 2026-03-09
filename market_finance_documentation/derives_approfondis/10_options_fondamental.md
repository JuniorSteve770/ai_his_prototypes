# 📉 Module 10 — Options : Les Fondamentaux

> **Objectif** : Comprendre le droit (mais non l'obligation) d'acheter ou de vendre. L'asymétrie du risque.

---

## 1. Définition et Vocabulaire 🔑

Une **Option** est un contrat qui donne à son acheteur le droit (mais pas l'obligation) d'acheter ou de vendre :
*   Un actif sous-jacent ($S$).
*   À un prix fixé à l'avance (Strike $K$).
*   À une date future (Maturité $T$).

### Les 2 Types
*   **CALL (Option d'Achat)** : Je parie que le marché va monter.
*   **PUT (Option de Vente)** : Je parie que le marché va baisser (ou je me protège).

### Les 2 Positions (Long vs Short)
*   **Long Call** : J'achète le droit. Je paie une **Prime (Premium)**. Mon risque max est la prime. Mon gain est illimité.
*   **Short Call** : Je vends le droit. Je reçois la prime. Mon risque est illimité (si le marché explose).

> **Analogie** : Assurance Auto.
> *   Vous (Long Put) payez une prime chaque mois. Si vous avez un accident (le marché baisse), l'assureur vous rembourse.
> *   L'assureur (Short Put) encaisse la prime. Si vous avez un accident, il doit payer très cher.

---

## 2. Moneyness (Dans la monnaie ?) 💰

C'est la relation entre le prix du marché ($S$) et le Strike ($K$).

### Pour un Call :
1.  **ITM (In The Money)** : $S > K$. L'option a de la valeur intrinsèque. "Je peux acheter à 100 alors que ça vaut 120".
2.  **ATM (At The Money)** : $S = K$. "Je peux acheter au prix du marché".
3.  **OTM (Out The Money)** : $S < K$. L'option ne vaut rien (pour l'instant). "Je peux acheter à 100 alors que ça vaut 80... inutile".

### Pour un Put :
C'est l'inverse ($S < K$ est ITM).

---

## 3. Décomposition du Prix (Premium) 🏷️

$$ \text{Premium} = \text{Valeur Intrinsèque} + \text{Valeur Temps} $$

*   **Valeur Intrinsèque** : Ce que je gagnerais si j'exerçais *maintenant* ($Max(S-K, 0)$).
*   **Valeur Temps** : L'espoir que ça monte encore avant la fin. Plus la maturité est lointaine, plus la Valeur Temps est grande (car tout peut arriver).

---

## 4. Payoff à Maturité 📊

Le profil de gain est **Non-Linéaire** (contrairement au Forward).

### Long Call
*   Si $S_T < K$ : Payoff = 0 (J'abandonne l'option). Perte = Prime payée.
*   Si $S_T > K$ : Payoff = $S_T - K$.

### Long Put
*   Si $S_T > K$ : Payoff = 0.
*   Si $S_T < K$ : Payoff = $K - S_T$.
