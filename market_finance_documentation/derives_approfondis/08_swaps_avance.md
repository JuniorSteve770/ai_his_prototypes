# 🔧 Module 08 — Swaps : Concepts Avancés

> **Objectif** : Plonger dans la salle des marchés. OIS, Cross-Currency et Asset Swaps.

---

## 1. Cross-Currency Swap (XCCY) 🌏

Le "Cros-C" (prononcé Cross-Ci) est un Swap de devises + Swap de taux.
*   **Échange initial** : J'échange 100M € contre 110M $ (au Spot).
*   **Pendant la vie** : Je paie des intérêts en $ (SOFR), tu me paies des intérêts en € (ESTR).
*   **À la fin** : On ré-échange les capitaux au cours initial.

**Usage** : Permet aux entreprises d'emprunter dans une devise où elles ne sont pas connues, et de "swapper" la dette dans leur devise locale.
C'est le baromètre du stress sur le Dollar. Si le "Cross-Currency Basis" s'écarte, c'est qu'il manque de Dollars dans le système (Crise de liquidité).

---

## 2. OIS (Overnight Index Swaps) 🌙

Avant 2008, on utilisait l'LIBOR/EURIBOR (3 mois) comme taux sans risque.
Depuis la crise, on a réalisé que les banques pouvaient faire faillite en 3 mois.

Le nouveau taux sans risque est le taux au jour le jour (Overnight) :
*   **ESTR** (€)
*   **SOFR** ($)

Un **OIS** est un Swap où l'on échange :
*   Un taux Fixe.
*   Contre la moyenne géométrique des taux Overnight quotidiens.

C'est la mesure pure des anticipations de la Banque Centrale.

---

## 3. Asset Swap (ASW) 📦

Transforme une obligation standard en obligation à taux variable ("Floater").

*   J'achète une OAT France 10 ans (Taux Fixe 4%).
*   Je vends un Swap de Taux (Je reçois Variable, je paie Fixe 4%).
*   Résultat combiné : Je possède une "OAT Synthétique" qui me rapporte EURIBOR + Spread.

Le **Spread d'Asset Swap** mesure la cherté d'une obligation par rapport à la courbe des Swaps.
*   Positif : L'obligation paie mieux que les Swaps (Bon marché).
*   Négatif : L'obligation est chère (Investisseurs refuges type Flight-to-Quality).
