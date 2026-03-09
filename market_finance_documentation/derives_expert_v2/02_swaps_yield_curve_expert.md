# 🧠 Module Expert 02 — Swaps & Yield Curve

> **Niveau** : Expert
> **Sujet** : La construction de courbe post-2008. Le framework Multi-Courbe.

---

## 1. La Révolution "Multi-Curve" 🌐

Avant 2008, on disait : "L'argent vaut le même prix pour tout le monde". Une seule courbe pour projeter les flux (Euribor 3M) et pour les actualiser (Discounting).
**C'est fini.**

Aujourd'hui, il y a une fragmentation (Basis) :
*   **Projection Curve** : Dépend de l'indice du contrat (Euribor 3M, Euribor 6M, ESTR).
*   **Discounting Curve** : Dépend de la **Collatéralisation** du contrat.

### Le Tenor Basis (L'écart de fréquence)
Théoriquement, prêter 2 fois 3 mois ou 1 fois 6 mois devrait être équivalent.
En pratique, prêter 6 mois est plus risqué (risque de liquidité bancaire).
Donc :
$$ \text{Euribor 6M} > \text{Euribor 3M composé} $$
Cet écart ("Basis") se trade via des **Basis Swaps**.

---

## 2. OIS Discounting : Le Standard Or 👑

Si votre Swap est centralisé (LCH) ou sécurisé par un CSA (Credit Support Annex) standard :
*   Vous versez du collatéral (Cash) chaque jour à la chambre de compensation.
*   Ce Cash est rémunéré au taux sans risque au jour le jour (ESTR / SOFR).
*   **Conclusion** : Le taux d'actualisation de vos flux futurs DOIT être la courbe OIS (ESTR).

Imaginez un Swap Euribor 6M vs Fixe.
1.  On PROJETTE les flux variables avec la courbe **Euribor 6M** (qui inclut une prime de risque bancaire).
2.  On ACTUALISE tous les flux (Fixes et Variables) avec la courbe **ESTR** (OIS).

C'est ce "Dual Curve framework" qui rend les moteurs de pricing complexes.

---

## 3. Collateral Management (CSA) 🛡️

Le prix d'un dérivé dépend de son contrat de collatéral (CSA).
Si le CSA permet de déposer au choix du Dollar ou de l'Euro...
La banque va livrer la devise la moins chère ("Cheapest to Deliver Collateral").

*   Si les taux USD > Taux EUR : Je préfère garder mes USD (qui rapportent beaucoup) et livrer des EUR.
*   Cela crée une option implicite ("Cheapest to Deliver Option") qui impacte la valorisation du Swap.

---

## 4. Asset Swap Spread vs Z-Spread 📊

Comment juger si une obligation est chère ?

### A. Asset Swap Spread (ASW)
*   On suppose que l'investisseur achète l'obligation à son prix de marché, et la couvre immédiatement en taux variable via un Swap.
*   L'ASW est la marge nette au-dessus de l'Euribor.
*   **Défaut** : Suppose que l'obligation trade au Pair (100%). Si l'obligation est à 80%, le calcul est faussé (Pull-to-Par).

### B. Z-Spread (Zero-Volatility Spread)
*   C'est le spread constant qu'il faut ajouter à toute la courbe des taux Zéro-Coupon pour retrouver le prix de l'obligation.
*   Plus précis mathématiquement. C'est la mesure préférée des Quants.

> **Règle** : Pour une obligation au Pair, ASW $\approx$ Z-Spread. Pour une obligation décotée (Distressed), Z-Spread est roi.
