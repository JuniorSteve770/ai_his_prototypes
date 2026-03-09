# 🧠 Module Expert 01 — Rates Trading

> **Niveau** : Expert
> **Sujet** : La mécanique fine des taux courts (STIR) et les biais de convexité.

---

## 1. STIR Futures (Short Term Interest Rates) 📉

Les Futures sur taux courts (Euribor 3M, SOFR 3M) sont les briques de base de la courbe des taux.

### A. La Mécanique du "Pack" et du "Bundle"
Les traders ne tradent pas un seul contrat (ex: Mars 2026), mais des blocs entiers.
*   **Pack** : 4 contrats trimestriels consécutifs (1 an de courbe).
    *   *White Pack* : Année 1.
    *   *Red Pack* : Année 2.
    *   *Green Pack* : Année 3.
    *   *Blue Pack* : Année 4.
    *   *Gold Pack* : Année 5.
*   **Bundle** : Tous les contrats jusqu'à 2 ans, 3 ans, etc.

> **Stratégie** : Acheter le "Red Pack" = Parier que les taux vont baisser dans 1 an.

### B. Le Biais de Convexité (Convexity Bias)
Attention piège.
$$ \text{Future Rate} > \text{Forward Rate} $$
Pourquoi ?
*   **Future** : Margé quotidiennement (Mark-to-Market). Si les taux montent, le prix du Future baisse, je perds de l'argent, ET je dois financer cette perte à des taux plus élevés. Double peine.
*   **Forward** : Payé à la fin. Pas de friction quotidienne.

Pour compenser ce risque de trésorerie sur le Future, le marché demande un rendement supérieur (Convexity Adjustment).
Ce bias vaut quelques points de base (bp) sur le court terme, mais peut atteindre **20-30 bps** sur le Gold Pack (5 ans). Ne jamais l'oublier dans un pricing.

---

## 2. Futures Obligataires & la "Cheapest to Deliver" (CTD) 📜

Le Future Bund (FGBL) est un contrat sur une obligation fictive de 10 ans à 6%.
Le vendeur a le droit de livrer n'importe quelle obligation allemande (8.5 à 10.5 ans d'échéance).

### Le facteur de conversion (CF)
Pour rendre les obligations comparables, on applique un coefficient.
$$ \text{Prix Facturé} = \text{Prix Future} \times CF + \text{Intérêts Courus} $$

### La dynamique de la CTD
*   Si les taux sont **hauts** (> 6%) : La CTD est l'obligation avec la **plus longue durée** et le **plus bas coupon**.
*   Si les taux sont **bas** (< 6%) : La CTD est l'obligation avec la **plus courte durée**.

> **Trading Insight** : Quand on change de régime de taux (de 5% à 7% par exemple), la CTD change ("CTD Switch"). Cela crée des sauts de prix violents sur le Future.

---

## 3. Stratégies de Courbe (Curve Trading) 🎢

On ne parie pas sur "Les taux montent". On parie sur "La forme de la courbe change".

### A. Steepener (Pentification)
Parier que les taux longs vont monter plus vite que les taux courts (ou baisser moins vite).
*   **Bull Steepener** : La Banque Centrale baisse les taux courts. (Début de récession).
*   **Bear Steepener** : L'inflation revient, les taux longs explosent. (Reprise éco).

### B. Flattener (Aplatissement)
Parier que l'écart Long-Court se réduit.
*   **Bear Flattener** : La Banque Centrale monte les taux courts pour tuer l'inflation.
*   **Bull Flattener** : Fuite vers la qualité (on achète du Long terme), récession anticipée.

### C. Butterfly (Papillon)
Parier sur la courbure (Curvature) sans prendre de risque directionnel.
*   **Long Butterfly** : Acheter 2 ans, Vendre 5 ans, Acheter 10 ans. (Parier que le 5 ans va monter relatif aux ailes).
