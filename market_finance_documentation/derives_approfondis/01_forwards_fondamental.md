# 📉 Module 01 — Forwards : Les Fondamentaux

> **Objectif** : Comprendre le plus simple et le plus ancien des produits dérivés. L'accord "ferme" entre deux parties.

---

## 1. Définition et Concept 🤝

Un **Forward** (Contrat à terme de gré à gré) est un accord entre deux parties pour :

* Acheter ou Vendre un actif (Sous-jacent).
* À une date future précise (Maturité $T$).
* À un prix fixé aujourd'hui (Prix Forward $K$ ou $F_0$).

**Ce n'est PAS une option.** Vous ne pouvez pas changer d'avis. À la date $T$, la transaction **DOIT** avoir lieu, quel que soit le prix du marché.

### Exemple Concret (Le Boulanger et le Meunier)

* **Boulanger** : A peur que le prix du blé explose. Il veut bloquer son coût.
* **Meunier** : A peur que le prix du blé s'effondre. Il veut sécuriser sa vente.
* **Contrat** : "Dans 6 mois, je t'achète 1 tonne à 200€."
  * Si dans 6 mois le blé vaut 300€ : Le Boulanger gagne (il paie 200€).
  * Si dans 6 mois le blé vaut 100€ : Le Boulanger perd (il paie 200€ alors qu'il aurait pu l'avoir à 100€ au marché). Mais il a eu sa sécurité.

---

## 2. Le Payoff (Profil de Gain) 📊

Le gain à maturité ($S_T$ = Prix Spot final, $K$ = Prix fixé) est **linéaire**.

### Pour l'Acheteur (Long Position)

$$
\text{Payoff} = S_T - K
$$

* Il gagne si le marché monte ($S_T > K$).
* Il perd si le marché baisse ($S_T < K$).
* Gain potentiel illimité, Perte potentielle illimitée (jusqu'à $S_T=0$).

### Pour le Vendeur (Short Position)

$$
\text{Payoff} = K - S_T
$$

* C'est l'inverse exact (Jeu à somme nulle).

---

## 3. Le Risque de Contrepartie (Bilateral) ⚠️

Le problème majeur du Forward est qu'il est **OTC (Over-The-Counter)**. Il n'y a pas d'arbitre.

* Si le Boulanger fait faillite avant 6 mois, le Meunier n'a plus d'acheteur.
* Si le cours du blé explose, le Meunier peut être tenté de fuir ses obligations pour vendre plus cher ailleurs.

C'est pour cela que les Forwards nécessitent des lignes de crédit (Credit Lines) entre les banques. La **CVA (Credit Valuation Adjustment)** est le prix qu'on donne à ce risque.

---

## 4. Différence Forward vs Spot

* **Spot** : Échange immédiat (T+2 jours ouvrés généralement). "Cash and Carry".
* **Forward** : Échange différé. Le prix Forward n'est PAS une prédiction du futur. C'est un calcul mathématique basé sur le "Coût de portage" (voir Module Quant).

> **En résumé** : Le Forward est l'outil de base pour fixer un prix futur et éliminer l'incertitude.
