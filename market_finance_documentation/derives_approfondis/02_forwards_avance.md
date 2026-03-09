# 🔧 Module 02 — Forwards : Concepts Avancés

> **Objectif** : Découvrir comment les professionnels utilisent les Forwards sur le Change (FX) et les Taux.

---

## 1. FX Forwards & Points de Swap 💱

Sur le marché des changes, on ne cotent pas le prix complet (ex: 1.1250), mais les **Points de Swap**.

### La Cotation
$$ \text{Forward Rate} = \text{Spot Rate} + \text{Swap Points} $$

*   Les points de swap reflètent le **différentiel de taux d'intérêt** entre les deux devises.
*   Si les taux USD sont > taux EUR, le Dollar a un "Yield Advantage". Le Forward EUR/USD sera inférieur au Spot (Discount).

### Application : Le FX Swap
C'est l'outil de gestion de trésorerie le plus utilisé au monde.
*   J'ai des Euros aujourd'hui, j'ai besoin de Dollars pour 3 mois.
*   Opération combinée :
    1.  Je VENDS mes Euros au Spot (j'obtiens des $).
    2.  J'ACHÈTE mes Euros à terme (Forward 3 mois) pour rembourser.
*   Cela revient à un prêt collatéralisé.

---

## 2. FRA (Forward Rate Agreements) 📉

Un FRA est un Forward sur... un taux d'intérêt.
*   "Dans 3 mois, je veux garantir un taux d'emprunt de 4% pour une durée de 6 mois".
*   Sous-jacent : EURIBOR (ou SOFR/ESTR aujourd'hui).

**Mécanisme de règlement (Cash Settlement)** :
Contrairement au blé, on ne se livre pas "un taux". On se verse la différence.
*   Si le taux réel monte à 5% : La banque me verse la différence (1%).
*   Si le taux réel baisse à 3% : Je verse la différence à la banque.
*   Résultat : J'ai bien payé 4% au final.

---

## 3. NDF (Non-Deliverable Forwards) 🚫

Certaines monnaies (BRL Brésilien, KRW Coréen, INR Indien) ne sont pas convertibles librement à l'étranger (contrôle des changes).
Impossible de livrer physiquement des Roupies à Londres.

On utilise un **NDF** :
*   C'est un Forward virtuel.
*   À maturité, on ne livre pas la devise. On paie la différence (P&L) en **USD**.
*   Très utilisé par les multinationales pour couvrir leur risque émergent.

---

## 4. Synthetic Forwards 🧪

On peut créer artificiellement un Forward avec des options (Put-Call Parity) :
$$ \text{Long Call} + \text{Short Put} = \text{Long Forward} $$
(Au même strike et maturité).
C'est une relation d'arbitrage fondamentale surveillée par les algos.
