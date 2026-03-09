# 🔧 Module 11 — Options : Concepts Avancés

> **Objectif** : Comprendre comment les traders gèrent leur risque. Les Grecques et la Volatilité.

---

## 1. Les Grecques (Sensibilités) 🇬🇷

Le prix d'une option dépend de 5 facteurs. On mesure la sensibilité à chacun avec une lettre grecque :

*   **Delta ($\Delta$)** : Sensibilité au prix du sous-jacent ($S$).
    *   "Si l'action monte de 1€, mon option gagne combien ?"
    *   Delta d'un Call ATM $\approx 0.5$.
*   **Gamma ($\Gamma$)** : Sensibilité du Delta. ("La courbure").
    *   "Si l'action monte, mon Delta change de combien ?"
    *   Crucial pour les stratégies de couverture dynamique.
*   **Vega ($\nu$)** : Sensibilité à la Volatilité ($\sigma$).
    *   "Si le marché devient nerveux (VIX monte), mon option vaut plus cher ?"
    *   Oui, car la probabilité d'aller ITM augmente.
*   **Theta ($\Theta$)** : Sensibilité au Temps ($T$).
    *   "Combien je perds chaque jour qui passe ?" (Time Decay).
    *   Le Theta est toujours négatif pour l'acheteur (l'option "pourrit" avec le temps).
*   **Rho ($\rho$)** : Sensibilité aux Taux d'intérêt ($r$). (Moins important).

---

## 2. Volatilité Implicite vs Historique 📉

C'est LE concept le plus important.

*   **Volatilité Historique** : "L'action a bougé de 20% par an sur le passé". (C'est un fait).
*   **Volatilité Implicite (IV)** : "Le marché *anticipe* que l'action bougera de 25% dans le futur". (C'est le prix).

Le prix d'une option est coté en Volatilité Implicite.
Si l'IV est haute (ex: 40%), les options sont chères. (Peur sur le marché).

---

## 3. Le Smile de Volatilité (Skew) 😊

Le modèle théorique (Black-Scholes) suppose que la volatilité est constante quel que soit le Strike.
**C'est faux.**

Depuis le krach de 1987, les investisseurs ont peur des krachs.
*   Ils achètent massivement des Puts lointains (OTM) pour se protéger.
*   Donc les Puts OTM sont plus chers (Vol Implicite plus élevée).
*   Cela crée une courbe en forme de sourire ("Smile") ou de grimace ("Skew").

> **Conséquence** : On ne plugge pas "une" volatilité dans le modèle, mais une "surface de volatilité" entière.
