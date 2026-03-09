# 🧮 Module 06 — Futures : Quant & Application

> **Objectif** : Calculer combien de contrats acheter pour se couvrir ("Hedge Ratio") et comprendre pourquoi Futures $\neq$ Forwards en théorie.

---

## Part 1 : Modèle - Futures vs Forwards (Ajustement de Convexité)

En théorie, si les taux d'intérêts sont **constants**, $Prix_{Fut} = Prix_{Fwd}$.
En pratique, les taux bougent (Corrélation entre Taux et Asset).

### L'Impact du Mark-to-Market (Marge)
*   Avec un Forward, on paie tout à la fin.
*   Avec un Future, on reçoit/paie les gains chaque jour. Ces gains peuvent être **réinvestis** au taux du jour.

**La Formule d'Ajustement (Convexity Adjustment) :**
$$ Futures Rate = Forward Rate - \frac{1}{2} \sigma^2 T^2 $$
(Formule simplifiée pour les taux courts type Eurodollar/SOFR).

*   Plus la volatilité ($\sigma$) est grande, plus le Future vaut moins que le Forward.
*   C'est un biais technique crucial pour les traders de taux (STIR Traders).

---

## Part 2 : Application - Le Hedge Ratio Optimal ($\beta$) 🛡️

### Cas : Gérant de Portefeuille Actions (Asset Manager)
*   **Portefeuille** : 100M€ d'actions technologiques européennes.
*   **Crainte** : Un krach boursier le mois prochain.
*   **Outil** : Vendre des Futures Euro Stoxx 50 (FESX).

### 1. Le Problème du Beta ($\beta$)
Le portefeuille du gérant (Tech) est plus volatil que le marché (Euro Stoxx).
Si le marché perd 1%, le portefeuille perd 1.5%.
$$ \beta = 1.5 $$

### 2. Calcul du Nombre de Contrats ($N$)
*   Valeur du Future ($V_F$) : 4000 points $\times$ 10€ = 40,000€.
*   Valeur du Portefeuille ($V_P$) : 100,000,000€.

Formule du Hedge Ratio :
$$ N = - \beta \times \frac{V_P}{V_F} $$

$$ N = - 1.5 \times \frac{100,000,000}{40,000} = - 3,750 $$

Le gérant doit **VENDRE (Short) 3,750 contrats Futures**.

### 3. Résultat (Scenario de Krach)
*   L'Euro Stoxx perd 10%.
*   Le Portefeuille perd 15% (à cause du Beta). Perte = -15M€.
*   Les Futures (Short) gagnent 10%. Gain = 3,750 $\times$ 40,000 $\times$ +10% = +15M€.
*   Total P&L = 0€. Le portefeuille est parfaitement immunisé (Beta-Neutral).

> **Note** : C'est une couverture "Delta Neutre". Il faut réajuster le nombre de contrats régulièrement si le Beta change car la composition du portefeuille a changé (Dynamic Hedging).
