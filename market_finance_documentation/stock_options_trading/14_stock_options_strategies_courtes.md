# 🦅 Module Stock Options 14 — Stratégies Courtes (< 60 Jours)

> **Objectif** : Comprendre pourquoi les traders pro adorent la fenêtre 45-21 jours. C'est mathématique.

---

## 1. La Règle des 45 Jours (Theta Decay Curve) ⏳

La valeur temps d'une option (Theta) ne fond pas de manière linéaire.
C'est comme un glaçon en été.
*   De 90 jours à 60 jours : Ça fond doucement.
*   De 60 jours à 30 jours : Ça commence à couler.
*   **De 30 jours à 0 jours : Ça disparait à vue d'œil.**

### Le Sweet Spot du Vendeur (The Premium Seller Zone)
Les vendeurs d'options (Income Traders) ouvrent leurs positions vers **45 jours** (DTE - Days To Expiration).
Pourquoi ?
1.  La prime est encore grasse (chère).
2.  L'accélération de la perte de valeur (Theta) va commencer.
3.  Ils rachètent l'option (Take Profit) vers **21 jours**. Ils ne gardent jamais jusqu'à la fin (trop de risque Gamma).

---

## 2. Stratégies de Rendement (Income) 💰

Le but n'est pas de faire x10, mais de faire +2% par mois régulièrement.

### A. Le Cash Secured Put (CSP) - "Être payé pour acheter"
*   **Scénario** : Vous voulez acheter Nvidia à 100$, mais elle est à 110$.
*   **Action** : Au lieu d'attendre bêtement, vous VENDEZ un Put Strike 100$ (échéance 30 jours). Vous encaissez 200$ de prime.
*   **Résultat** :
    *   Si Nvidia finit > 100$ : Vous gardez les 200$. (Rendement généré sur du cash qui dort).
    *   Si Nvidia finit < 100$ : Vous êtes obligé d'acheter à 100$. Mais votre coût de revient est 100 - 2 = 98$. Vous avez acheté moins cher que prévu !

### B. Le Covered Call (CC) - "Louer ses actions"
*   **Scénario** : Vous possédez 100 actions Apple. Elles ne bougent pas trop.
*   **Action** : Vous VENDEZ un Call Strike OTM (hors monnaie). Vous encaissez la prime.
*   **Risque** : Que l'action explose à la hausse. Vos gains sont plafonnés au Strike. C'est une stratégie de "marché plat ou légèrement haussier".

### C. La Roue (The Wheel Strategy) 🎡
La combinaison ultime des deux :
1.  Vendre des **Puts** jusqu'à ce qu'on soit exercé (On achète l'action).
2.  Une fois propriétaire, vendre des **Covered Calls** jusqu'à ce qu'on soit exercé (On vend l'action).
3.  Recommencer à l'étape 1.
C'est une machine à générer du Cash Flow, tant que l'action ne fait pas faillite.

---

## 3. Stratégies Directionnelles (Spéculation) 🚀

Ici, on ACHÈTE des options. Le temps joue contre nous. Il faut aller vite.

### A. Le Long Call / Long Put (Simple)
*   **Problème** : Si le marché ne bouge pas, vous perdez de l'argent chaque jour (Theta).
*   **Solution** : Acheter "In The Money" (Delta 0.70) pour avoir moins de valeur temps et plus de valeur intrinsèque. Se donner du temps (achetez 60 jours, revendez au bout de 10 jours).

### B. Earnings Plays (Jouer les résultats) 🧨
*   **Avant les résultats** : La volatilité implicite (IV) monte en flèche. Les options sont hors de prix.
*   **Après les résultats (IV Crush)** : La volatilité s'effondre instantanément.
*   **Stratégie** : VENDRE des options juste avant les résultats (Iron Condor) pour profiter du crash de la volatilité. (C'est risqué si l'action fait +20%).

---

## 4. Contraintes pour le Trader (Pourquoi < 60 jours ?)

1.  **Prédictibilité** : Il est plus facile de prévoir la tendance sur 3 semaines que sur 6 mois.
2.  **Capital Rotation** : Bloquer son capital (Marge) pendant 6 mois pour un rendement de 5% est inefficace. Mieux vaut faire 6 trades de 1 mois à 1%.
3.  **Gestion des "Grecs"** : Après 60 jours, les options deviennent très sensibles aux taux d'intérêt (Rho) et le Vega (Volatilité) est trop "lourd". À court terme, c'est le **Prix** et le **Theta** qui dominent. C'est plus "propre" à trader.
