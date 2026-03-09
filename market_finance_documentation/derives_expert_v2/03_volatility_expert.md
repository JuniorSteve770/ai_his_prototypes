# 🧠 Module Expert 03 — Volatility & Options

> **Niveau** : Expert
> **Sujet** : Au-delà de Black-Scholes. La dynamique de la surface de volatilité.

---

## 1. La Surface de Volatilité (The Vol Surface) 🌊

La volatilité n'est pas un chiffre, c'est une nappe en 3D : $(K, T, \sigma)$.
*   Axe X : Strike (Moneyness).
*   Axe Y : Maturité (Temps).
*   Axe Z : Volatilité Implicite.

### Le Smile (Sourire) - Axe des Strikes
Les options OTM (Puts lointains) valent plus cher. Pourquoi ?
*   **Crashophobia** : Les investisseurs surpaient les Puts pour se protéger d'un -20%.
*   **Skew** : La pente du smile. Sur les marchés actions, le Skew est négatif (Puts chers, Calls pas chers). Sur les changes (FX), il dépend de la devise refuge.

### La Structure par Terme - Axe du Temps
*   La volatilité court terme bouge violemment.
*   La volatilité long terme est plus stable (Mean Reversion).

---

## 2. Dynamique du Smile : Sticky Strike vs Sticky Delta 🍯

Quand le marché bouge ($S$ change), comment bouge la volatilité implicite ($\sigma(K)$) ? C'est crucial pour le Hedging.

### A. Sticky Strike (Règle du "Collant au Strike")
*   On suppose que la Volatilité d'un Strike fixe (ex: 4000) ne change pas, même si le marché bouge.
*   $\frac{\partial \sigma_{K}}{\partial S} = 0$.
*   Utilisé pour les marchés calmes (Range bound).

### B. Sticky Delta (Règle du "Collant au Delta")
*   On suppose que la courbe de vol "suit" le marché.
*   La volatilité d'un Call Delta 25 reste constante. (Donc le Strike absolu change).
*   Utilisé sur les marchés actions (Equity) et FX.
*   **Logique** : Si le marché baisse, la peur monte, donc TOUTES les volatilités montent. La nappe se déplace vers la gauche.

---

## 3. Les Grecques du 2nd Ordre (High Order Greeks) 🔬

Le Delta et le Gamma ne suffisent pas.

### A. Vanna ($\frac{\partial \Delta}{\partial \sigma}$)
Comment mon Delta change si la Volatilité change ?
*   C'est la corrélation Spot-Vol.
*   Si le marché baisse (Spot $\downarrow$), la Vol monte (Vol $\uparrow$).
*   Le Vanna ajusté me dit combien de contrats Futures je dois vendre pour compenser cet effet "Double Whammy".

### B. Volga (ou Vomma) ($\frac{\partial \nu}{\partial \sigma}$)
La convexité de la volatilité. (Gamma de la Vega).
*   C'est la sensibilité de ma couverture Vega.
*   Les Market Makers sont toujours "Short Volga" sur les ailes (Strike extrêmes). C'est pour ça que les krachs font si mal : la volatilité explose, et leur besoin de couverture explose avec (Feedback loop).

---

## 4. Trading de Volatilité : Les Structures Classiques 🦋

Comment parier sur la Vol pure ?

*   **Straddle** : Achat Call ATM + Achat Put ATM.
    *   Pari : "Ça va bouger fort (peu importe le sens)". Véga Positif.
*   **Strangle** : Achat Call OTM + Achat Put OTM.
    *   Moins cher que le Straddle. Pari sur un mouvement TRÈS violent.
*   **Iron Condor** : Vente d'un Strangle large + Achat d'un Strangle encore plus large (protection).
    *   Pari : "Ça ne va pas bouger". On encaisse le Theta (le temps).
    *   C'est la stratégie préférée des vendeurs de vol (Income generation).

> **En résumé** : Trader la Vol, c'est trader la peur (Vega) et le temps (Theta). C'est une classe d'actifs à part entière.
