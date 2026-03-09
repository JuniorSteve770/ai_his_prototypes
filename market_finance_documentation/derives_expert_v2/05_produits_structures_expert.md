# 🧠 Module Expert 05 — Produits Structurés

> **Niveau** : Expert
> **Sujet** : L'ingénierie financière au service de l'épargne. Le montage LEGO.

---

## 1. La Philosophie du "Structuré" 🧩

Un produit structuré, c'est un package qui combine :
1.  Une **Obligation** (pour garantir le capital ou payer des coupons).
2.  Un ou plusieurs **Dérivés** (pour générer de la performance conditionnelle).

Le but est de transformer un profil de risque pour le rendre "vendable" à un client spécifique.

---

## 2. La Star : L'Autocall (Phoenix) 🔥

> *"Gagnez 8% par an, sauf si l'indice baisse de plus de 40% à la fin."*

C'est le produit dominant en Europe.
**Mécanisme** :
*   **Date de constatation (annuelle)** :
    *   Si l'indice est > Niveau Initial : Le produit s'arrête (**Auto-Call**). On rembourse 100% + Coupon (8%).
    *   Si l'indice est < Niveau Initial mais > Barrière de protection (-40%) : On continue. On paie le coupon (parfois) ou on le met en mémoire.
*   **A maturité (10 ans)** :
    *   Si l'indice est > -40% : On rembourse 100%.
    *   Si l'indice est < -40% : Le client perd la baisse réelle (ex: indice à -45%, client remboursé à 55%). Perte en capital.

### L'Ingénierie Derrière (Reverse Engineering)
Pour fabriquer ce rendement de 8% alors que les taux sont à 3%, la banque doit trouver de l'argent. Où ?
**En vendant de la volatilité.**

Le client, sans le savoir, est un **Vendeur d'Option Put Barrière Down-and-In**.
*   Le client vend une assurance contre le krach.
*   Il encaisse la prime de ce Put.
*   Cette prime finance le coupon alléchant de 8%.

> **Risque** : Le client porte le risque "Queue de distribution" (Tail Risk). Il gagne souvent un peu (8%), mais peut perdre beaucoup (50%) rarement.

---

## 3. Reverse Convertible 🔄

Plus simple que l'Autocall.
*   Investissement 100.
*   Coupon Garanti très élevé (ex: 12%).
*   Capital NON garanti à la fin.
    *   Si l'action > Strike : Remboursé 100.
    *   Si l'action < Strike : Remboursé en actions (donc perte de valeur).

**Construction** :
$$ \text{Reverse Conv} = \text{Achat Obligation} + \text{Vente Put (Strike K)} $$
Le coupon élevé vient de la prime du Put vendu.

---

## 4. Capital Guaranteed Products 🛡️

Pour les clients averses au risque.
*   "Garantie 100% du capital + 50% de la hausse du CAC 40".

**Construction** :
1.  **Zéro-Coupon** : J'investis 90€ aujourd'hui dans une obligation sûre qui vaudra 100€ dans 5 ans. (Le capital est sécurisé).
2.  **Call Option** : Avec les 10€ restants, j'achète des Calls sur le CAC 40. (La participation à la hausse).

Plus les taux d'intérêt sont hauts, moins le Zéro-Coupon est cher (ex: 80€), donc plus j'ai d'argent (20€) pour acheter des options $\rightarrow$ Meilleure performance.
C'est pourquoi les produits structurés redeviennent attractifs quand les taux montent.
