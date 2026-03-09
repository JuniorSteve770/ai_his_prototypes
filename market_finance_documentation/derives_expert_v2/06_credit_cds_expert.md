# 🧠 Module Expert 06 — Credit Derivatives (CDS)

> **Niveau** : Expert
> **Sujet** : Isoler et trader le risque de faillite.

---

## 1. Le CDS (Credit Default Swap) ☠️

C'est une assurance contre le défaut de paiement.

*   **Acheteur de Protection** : Paie une prime trimestrielle (le "Spread", ex: 150 bps/an).
*   **Vendeur de Protection** : Reçoit la prime. Si l'entité de référence (ex: L'Italie, ou Hertz) fait défaut ("Credit Event"), il doit payer la perte.

**Credit Event** : Faillite, Défaut de paiement, Restructuration de dette.

### Le Règlement (Settlement)
Aujourd'hui, c'est une enchère (Auction).
Si Hertz fait faillite, ses obligations ne valent plus que 30% (Recovery Rate).
Le Vendeur de CDS doit payer la différence : $100\% - 30\% = 70\%$ du notionnel à l'acheteur.

---

## 2. Le Triangle du Crédit (Formule Magique) 📐

Lien fondamental entre le Spread CDS ($S$), la Probabilité de Défaut ($PD$) et le Taux de Recouvrement ($R = Recovery$).

$$ S \approx PD \times (1 - R) $$
ou
$$ PD \approx \frac{S}{1 - R} $$

**Exemple** :
*   Le CDS d'une entreprise trade à 400 bps (4%).
*   On estime qu'en cas de faillite, on récupère 40% ($R=0.4$).
*   Quelle est la probabilité de faillite implicite par an ?
$$ PD \approx \frac{0.04}{1 - 0.4} = \frac{0.04}{0.6} \approx 6.6\% $$

Le marché estime qu'il y a 6.6% de chance que la boite coule cette année.

---

## 3. Indices de Crédit : iTraxx & CDX 🌐

Comme le CAC 40 pour les actions, il existe des indices pour le crédit.
*   **iTraxx Europe Main** : Les 125 entreprises européennes les plus liquides (Investment Grade).
*   **iTraxx Crossover (Xover)** : Les 75 entreprises High Yield (Risquées).
*   **CDX IG / HY** : Les équivalents pour l'Amérique du Nord.

Ces indices sont les instruments les plus liquides pour :
1.  **Macro Hedge** : "Je pense que l'économie va crasher". J'achète de la protection sur l'iTraxx Main.
2.  **Correlation Trading** : Trader l'indice contre ses composants.

---

## 4. First-to-Default (FTD) & CDO (Le retour ?) 🧟

*   **FTD (First to Default)** : Un panier de 5 entreprises. Je paie si la *première* des 5 fait faillite. Très risqué (forte corrélation).
*   **CDO (Collateralized Debt Obligation)** : On coupe le risque en tranches (Equity, Mezzanine, Senior).
    *   Tranche Equity : Prend les premières pertes (Taux très élevé).
    *   Tranche Senior : Ne perd que si tout le monde a fait faillite (Noté AAA).

Ces produits (responsables de 2008) existent encore, mais sous forme synthétique (CSO - Collateralized Synthetic Obligations) et sont très régulés.

> **Conclusion** : Le marché du Crédit est celui qui réagit le premier aux crises. "Credit spreads widen before stocks fall".
