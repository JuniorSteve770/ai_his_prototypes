# 📉 Module 04 — Futures : Les Fondamentaux

> **Objectif** : Comprendre pourquoi le monde entier s'est mis d'accord pour "standardiser" les Forwards.

---

## 1. Définition et Différence Forward vs Futures 📊

Un **Future** est strictement identique à un Forward (Obligation "ferme" d'acheter/vendre à $K$ à $T$), MAIS avec une différence cruciale :

*   **Le Forward** est privé, OTC, risqué.
*   **Le Future** est public, coté en Bourse, standardisé, sans risque de crédit.

### Exemples de Futures (Standardisés)
*   **Indices Boursiers** : E-mini S&P 500 (ES), Euro Stoxx 50 (FESX).
*   **Taux** : Euro-Bund (FGBL), 10-Year US Treasury Note (TY).
*   **Matières Premières** : WTI Crude Oil (CL), Gold (GC), Corn (ZC).
*   **Devises** : EUR/USD (6E).

> **A noter** : Chaque contrat a une "taille" (Contract Size) et une "valeur de mouvement" (Tick Value). Ex: 1 point sur le S&P 500 = 50$.

---

## 2. Le Rôle de la Chambre de Compensation (CCP) ⚖️

La **Clearing House** (LCH, ICE Clear, CME Clearing) est le cœur du système.
Elle s'interpose dans TOUTES les transactions.

*   Si Alice achète un Future à Bob.
*   En réalité : Alice achète à la CCP. La CCP achète à Bob.
*   Alice et Bob ne se connaissent pas.
*   Si Bob fait faillite, c'est la CCP qui paie Alice.

**Comment la CCP garantit-elle cela ?** Grâce aux marges.

---

## 3. Le Mécanisme des Marges (Appel de Marge) 🔔

Pour jouer, il faut déposer une caution.

### A. Initial Margin (Marge Initiale)
Pour ouvrir une position (ex: Acheter 1 contrat pétrole à 70,000$), vous ne payez pas 70,000$.
Vous déposez une **Garantie** (Collatéral) d'environ 5-10% (ex: 5,000$).
C'est l'**Effet de Levier**.

### B. Variation Margin (Marge de Variation) - Mark-to-Market
Tous les soirs, à la clôture, on recalcule la valeur de votre position.
*   Si vous gagnez 200$ : La CCP vous verse 200$ cash sur votre compte (pris au perdant).
*   Si vous perdez 200$ : La CCP prélève 200$ sur votre compte.

**L'Appel de Marge (Margin Call)** :
Si votre compte passe sous un seuil critique (Maintenance Margin), la CCP vous appelle : "Remettez de l'argent avant 10h00 demain, sinon on liquide tout".

---

## 4. Standardisation (L'Industrialisation) 🏭

Contrairement au Forward sur mesure, le Future est rigide :
*   **Dates d'échéance fixes** : 3e vendredi de Mars, Juin, Septembre, Décembre.
*   **Qualité fixe** : "Pétrole WTI livrable à Cushing, Oklahoma, densité API entre 37° et 42°".
*   **Mode de règlement** : Cash Settlement (Indice) ou Livraison Physique (Matières Premières, Obligations).

> **En résumé** : Le Future est l'outil des spéculateurs et des traders haute fréquence (HFT) car il est liquide, transparent et sécurisé.
