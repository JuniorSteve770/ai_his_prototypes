# 📉 Module 07 — Swaps : Les Fondamentaux

> **Objectif** : Comprendre le plus gros marché du monde (500 Trillions $). L'échange de flux.

---

## 1. Le Concept de l'IRS (Interest Rate Swap) 🔄

Le Swap de Taux est un accord pour échanger deux séries de paiements futurs.
Généralement : **Fixe contre Variable**.

### Pourquoi faire un Swap ?
*   **Entreprise A** : Emprunte à Taux Variable (pour profiter des taux bas actuels) mais a peur que les taux montent. Elle veut payer du **Fixe**.
*   **Entreprise B** : A de la dette à Taux Fixe (coûteuse) et pense que les taux vont baisser. Elle veut payer du **Variable**.

**La solution** : Elles ne touchent pas à leurs emprunts initiaux. Elles signent un contrat "à côté" (Swap) pour échanger leurs intérêts.

---

## 2. Anatomie d'un Swap 🦵

Un Swap a deux jambes ("Legs").
Supposons un Notionnel de 100M€. Durée 5 ans.

### Jambe Fixe (Fixed Leg)
*   Payeur : Entreprise A.
*   Taux : 3.00% (Swap Rate).
*   Fréquence : Annuelle.
*   Flux : A paie 3M€ chaque année à B.

### Jambe Variable (Floating Leg)
*   Payeur : Entreprise B.
*   Taux : EURIBOR 6 Mois.
*   Fréquence : Semestrielle.
*   Flux : B paie (EURIBOR x Notionnel) tous les 6 mois à A.

> **Netting** : En réalité, A et B ne s'envoient pas les sommes totales. On calcule la différence (Net) et seul le perdant paie la différence.

---

## 3. L'Avantage Comparatif (Ricardo) 🧠

C'est la raison d'être économique du Swap.
Certaines entreprises ont un accès privilégié au marché Taux Fixe (bien notées), d'autres au marché Taux Variable (banques).
En s'échangeant leurs conditions via un Swap, **les deux parties sont gagnantes** et réduisent leur coût global de financement.
