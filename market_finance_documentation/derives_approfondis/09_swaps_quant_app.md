# 🧮 Module 09 — Swaps : Quant & Application

> **Objectif** : Construire la courbe des taux ("The Zero Curve") et pricer un Swap.

---

## Part 1 : La Courbe Zéro-Coupon (Bootstrapping) 📈

Pour valoriser n'importe quel instrument financier, il faut actualiser ses flux futurs.
$$ PV = \frac{CF}{(1+r)^t} $$

Problème : Quel "r" utiliser ? Le taux 1 an ? 5 ans ?
Il nous faut la **Courbe Zéro-Coupon** (Zero Curve). Mais elle n'est pas observable directement ! On observe des prix de marché (OIS, FRA, Futures).

### L'Algo de Bootstrapping (Le "Tirage de bottes")
On construit la courbe pas à pas, du court terme vers le long terme.
1.  **T=1 jour** : On prend le taux ESTR.
2.  **T=3 mois** : On utilise le Future Euribor.
3.  **T=1 an** : On a besoin du taux Zéro 1 an. On sait que le Swap 1 an vaut Par. On "inverse" la formule pour trouver le taux Zéro qui fait matcher le prix du Swap.
4.  **T=2 ans** : On utilise le taux Zéro 1 an (trouvé juste avant) pour actualiser la première jambe, et on en déduit le taux Zéro 2 ans.

C'est un processus itératif fondamental en finance quantitative.

---

## Part 2 : Valorisation (Pricing) d'un Swap 🏷️

Un Swap vaut **Zéro** à l'initiation (c'est le principe, on ne s'échange pas d'argent au début, c'est "Fair").
Mais 1 an plus tard, les taux ont bougé. Le Swap a une valeur positive pour l'un, négative pour l'autre.

### Méthode 1 : Différence d'Obligations
$$ V_{Swap} = V_{Fixe} - V_{Variable} $$
*   On considère que l'on est "Long" une obligation à taux fixe et "Short" une obligation à taux variable.
*   $V_{Variable}$ est toujours égale au Notionnel (aux dates de reset). C'est magique.
*   Il suffit donc de pricer la jambe fixe avec les nouveaux taux.

### Méthode 2 : Portefeuille de FRA
On décompose le Swap en une série de petits FRA (Forward Rate Agreements).
On calcule le gain/perte sur chaque période future, et on actualise le tout.

---

## Part 3 : Gestion du Risque de Crédit (CVA) 🛡️

Depuis Bâle III, on doit intégrer le risque que la contrepartie fasse défaut.
$$ Prix_{Reel} = Prix_{SansRisque} - CVA $$

**CVA (Credit Valuation Adjustment)** :
$$ CVA \approx \sum (EE \times PD \times LGD) $$
*   **EE (Expected Exposure)** : Combien on risque de perdre en moyenne à la date $t$. (Simulé par Monte Carlo).
*   **PD (Probability of Default)** : Probabilité que la banque en face fasse faillite (tiré des CDS).
*   **LGD (Loss Given Default)** : Ce qu'on récupère (souvent 40%).

C'est le calcul le plus gourmand en ressources informatiques ("Grid Computing").
