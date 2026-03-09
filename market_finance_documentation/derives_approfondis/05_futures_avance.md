# 🔧 Module 05 — Futures : Concepts Avancés

> **Objectif** : Comprendre la mécanique fine des Futures obligataires et le piège du "Roll".

---

## 1. Futures sur Obligations & Cheapest to Deliver (CTD) 📜

Le contrat Future sur le "Bund Allemand à 10 ans" est étrange.
Il n'existe pas d'obligation "parfaite" de 10 ans avec un coupon de 6%. Il existe des dizaines d'obligations réelles (OAT, Bunds) avec des maturités de 8.5 ans, 9.2 ans, 10.4 ans...

Le vendeur du Future a le choix ("Option de Livraison"). Il peut livrer n'importe laquelle de ces obligations éligibles (le **Gisement**).
Bien sûr, il va livrer la moins chère possible pour lui.

**Le Cheapest to Deliver (CTD)** : C'est l'obligation du panier qui minimise la perte du vendeur. Les traders passent leur journée à calculer quelle obligation est la CTD du moment.

---

## 2. Le Basis Risk (Risque de Base) ⚠️

Quand on se couvre avec un Future, on n'est jamais couvert à 100% parfaitement.

$$
\text{Base} = \text{Spot Price} - \text{Future Price}
$$

* **Convergence** : À maturité ($T$), la Base doit être nulle ($F_T = S_T$).
* **Risque** : Avant maturité, la Base fluctue. Si vous achetez du pétrole physique et vendez des Futures WTI, vous êtes couvert sur le prix, mais exposé à la Base (ex: pénurie locale de stockage).

---

## 3. Le Roll Yield (Le coût du roulement) 🔄

Les Futures expirent (tous les 3 mois). Un investisseur long terme (ex: un ETF Pétrole) ne veut pas être livré. Il doit **Rouler** sa position.

1. Vendre le contrat qui expire (ex: Mars).
2. Acheter le contrat suivant (ex: Juin).

Deux scénarios de courbe (Term Structure) :

### A. Contango (Report) - "Normal"

* Prix Futur > Prix Spot. (Le stockage coûte cher).
* On vend Mars à 50$, on rachète Juin à 52$.
* **On perd 2$ par baril**. C'est le "Negative Roll Yield". Cela détruit la performance des ETF long terme.

### B. Backwardation (Déport) - "Pénurie"

* Prix Futur < Prix Spot. (Tout le monde veut du pétrole *tout de suite*).
* On vend Mars à 55$, on rachète Juin à 50$.
* **On gagne 5$ par baril**. C'est le "Positive Roll Yield".

> **Règle d'or** : Ne jamais acheter un ETF Matières Premières sans regarder la courbe des Futures (Contango vs Backwardation).

---

## 4. Market Microstructure : Le HFT 🤖

Les Futures sont le terrain de chasse des algos **HFT (High Frequency Trading)**.

* Ils font du "Market Making" (fournissent de la liquidité).
* Ils arbitrent le Future contre l'ETF ou le Spot en quelques microsecondes.
* L'écart (Bid-Ask Spread) est souvent de 1 tick seulement.
