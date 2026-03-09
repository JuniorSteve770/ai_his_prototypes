# 🦅 Module Stock Options 13 — Les Bases du Trading

> **Objectif** : Comprendre le terrain de jeu spécifique des options sur actions (Equity Options). Ce n'est pas du Forex, ce n'est pas des Taux.

---

## 1. Le Contrat Standard (US Equity Options) 📜

Tout trader d'options commence par mémoriser ça :
$$ 1 \text{ Contrat} = 100 \text{ Actions} $$

*   Si vous voyez une option cotée à **2.50$**.
*   Vous ne payez pas 2.50$. Vous payez $2.50 \times 100 = \textbf{250\$}$.
*   C'est le **Multiplicateur**.

> **Conséquence** : L'effet de levier est natif. Avec 250$, vous contrôlez 100 actions qui valent peut-être 15,000$ (si l'action est à 150$).

---

## 2. Style Américain vs Européen 🇺🇸🇪🇺

*   **Indices (S&P 500 - SPX)** : Style Européen. Exerçable uniquement à la fin. Règlement en Cash. Traanquille.
*   **Actions (Apple - AAPL)** : Style Américain. Exerçable **n'importe quand**. Règlement en Titres (Physique).

### Le Risque d'Exercice Anticipé (Early Exercise)
C'est le piège.
Si vous avez VENDU un Call sur Apple, et que demain c'est le jour du **Dividende**...
L'acheteur du Call peut décider d'exercer son option ce soir pour devenir propriétaire de l'action et toucher le dividende demain.
*   **Résultat** : Vous vous réveillez le lendemain matin "Short 100 Actions Apple" (que vous devez livrer) et vous devez payer le dividende de votre poche.
*   **Règle** : Surveillez toujours la date "Ex-Dividend" si vous êtes Short Call ITM.

---

## 3. La Liquidité : Le Nerf de la Guerre 💧

Ne tradez JAMAIS d'options illiquides. Vous perdrez 10% juste sur le Spread à l'entrée, et 10% à la sortie.

### Les Métriques à surveiller
1.  **Volume** : Nombre de contrats échangés aujourd'hui. (Il faut > 1000).
2.  **Open Interest (OI)** : Nombre de contrats "ouverts" (stockés dans les portefeuilles). (Il faut > 5000).
3.  **Bid-Ask Spread** : L'écart Achat-Vente.
    *   Bon : Bid 2.45 - Ask 2.50 (Diff 0.05).
    *   Mauvais : Bid 2.00 - Ask 3.00 (Fuyez !).

> **Conseil** : Restez sur les "Mega Caps" (Apple, Tesla, Nvidia, SPY, QQQ). Oubliez les "Penny Stocks".

---

## 4. Les Cycles d'Expiration 📅

*   **Mensuelles (Monthlies)** : Expirent le 3e Vendredi de chaque mois. C'est le standard, le plus liquide.
*   **Hebdomadaires (Weeklys)** : Expirent tous les Vendredis. Très populaires pour le trading court terme (Gamma risk élevé).
*   **0DTE (Zero Days to Expiration)** : Options qui expirent le soir même. C'est du casino pur. Volatilité extrême. Déconseillé aux débutants.

---

## Conclusion
Le trading d'options sur actions est un métier de **précision**.
Vous devez avoir raison sur :
1.  La direction (Hausse/Baisse).
2.  Le timing (Avant l'expiration).
3.  La volatilité (Implosion/Explosion).
Si vous en ratez un, vous perdez.
