# 🧠 Module Expert 04 — Produits Exotiques (Non-Vanille)

> **Niveau** : Expert
> **Sujet** : Quand le Payoff dépend du chemin parcouru (Path Dependent).

---

## 1. Options Barrière (Barrier Options) 🚧

L'option s'active ou se désactive si le prix touche une barrière $B$.
C'est moins cher qu'une option Vanille (car il y a une condition restrictive).

### Les 4 Types
1.  **Down-and-Out** : L'option meurt si le prix baisse et touche $B$. (Scénario : "Ça baisse trop, je sors").
2.  **Down-and-In** : L'option n'existe pas, SAUF si le prix baisse et touche $B$. (Scénario : "J'achète le dip").
3.  **Up-and-Out** : L'option meurt si ça monte trop.
4.  **Up-and-In** : L'option naît si ça monte trop.

### Le Cauchemar du Trader : La Discontinuité
Imaginez un Call Down-and-Out avec Barrière à 100€.
*   Spot = 101€. L'option vaut encore quelque chose.
*   Spot = 99.99€. L'option vaut ZÉRO.
*   Juste au-dessus de 100€, le Delta est gigantesque/instable. Les traders détestent avoir une barrière proche ("Pin Risk"). Ils doivent couvrir agressivement, ce qui peut pousser le marché vers la barrière (Self-fulfilling prophecy).

---

## 2. Options Asiatiques (Asian Options) 🍚

Le Payoff ne dépend pas du prix final $S_T$, mais de la **Moyenne** des prix sur la période ($S_{avg}$).

$$ Payoff = Max(S_{avg} - K, 0) $$

**Usage** : Massivement utilisé sur les Matières Premières (Pétrole, Kérosène).
*   Air France achète du kérosène tous les jours. Ils ne veulent pas se couvrir sur le prix du 31 décembre, mais sur le prix moyen de l'année.
*   **Avantage** : La volatilité d'une moyenne est plus faible que la volatilité d'un prix spot. Donc l'option Asiatique est **moins chère** que la Vanille.

---

## 3. Options Digitales (Binaires) 0️⃣1️⃣

C'est du tout ou rien. (Betclic).

*   Si $S_T > K$ : Je paie un montant fixe (ex: 1M€).
*   Si $S_T < K$ : Je paie 0.

**Le Delta d'un Digital** est une fonction de Dirac (Pic infini au strike). Impossible à couvrir parfaitement avec le sous-jacent. On utilise des "Call Spreads" très serrés pour répliquer (lisser) le risque.

---

## 4. Lookback Options 👀

Le Payoff dépend du **Maximum** ou du **Minimum** atteint pendant la vie de l'option.
*   "J'achète au prix le plus bas de l'année".
*   Le rêve absolu de tout investisseur ("Buy the absolute low").
*   **Prix** : Extrêmement cher. C'est le produit de luxe de la finance.

---

> **Note sur le Pricing** :
> Pour ces produits, la formule de Black-Scholes ne suffit pas. On utilise des **Simulations de Monte Carlo** (lancer 100,000 scénarios aléatoires et faire la moyenne) ou des **Équations aux Dérivées Partielles (EDP)** résolues par Différences Finies.
