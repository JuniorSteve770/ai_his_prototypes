# 🧮 Module 12 — Options : Quant & Application

> **Objectif** : Comprendre la formule Nobel qui a changé la finance (Black-Scholes) et comment l'utiliser.

---

## Part 1 : Le Modèle Black-Scholes-Merton (BSM) 🏆

Publié en 1973. Il permet de donner un prix unique à une option Européenne.

### La Formule (Pour un Call)
$$ C = S N(d_1) - K e^{-rT} N(d_2) $$

*   $N(d)$ : La fonction de probabilité normale cumulée.
*   $d_1$ et $d_2$ : Des termes complexes dépendant de $S, K, r, T, \sigma$.

**Interprétation intuitive :**
*   $N(d_2)$ est la probabilité que l'option finisse ITM (exercée).
*   $N(d_1)$ est le Delta ($\Delta$) de l'option.
*   $S N(d_1)$ est ce que je reçois (l'action pondérée par le Delta).
*   $K e^{-rT} N(d_2)$ est ce que je paie (le Strike actualisé pondéré par la proba).

### Les Hypothèses (Critiques)
1.  La volatilité est constante (Faux -> Smile).
2.  Les prix suivent une marche aléatoire (Log-Normale). (Pas de sauts brutaux).
3.  Pas de coûts de transaction. (Faux -> Bid-Ask Spread).

---

## Part 2 : Arbres Binomiaux (Cox-Ross-Rubinstein) 🌳

Pour les options Américaines (exerçables n'importe quand), BSM ne marche pas bien.
On utilise un arbre :
*   À chaque pas de temps ($dt$), le prix peut monter ($u$) ou descendre ($d$).
*   On remonte l'arbre depuis la fin (Backward Induction).
*   À chaque nœud, on regarde : "Vaut-il mieux exercer l'option maintenant ou attendre ?"

C'est la méthode numérique standard.

---

## Part 3 : Application - Delta Hedging (Couverture Dynamique) 🛡️

### Cas : Market Maker (Vendeur d'Options)
*   Une banque vous vend un Call sur Apple. (Elle est Short Call).
*   Si Apple monte, elle perd de l'argent. Elle ne veut PAS prendre ce risque directionnel.
*   Elle veut juste empocher la marge.

### La Stratégie Delta-Neutre
1.  **Calcul du Delta** : Supposons $\Delta = 0.6$. (Si Apple monte de 1$, le Call monte de 0.60$).
2.  **Couverture** : Pour compenser la perte sur le Call (Short), la banque doit ACHETER 0.6 action Apple par option vendue.
3.  **Réajustement (Gamma)** :
    *   Si Apple monte, le Delta passe à 0.7. La banque doit racheter 0.1 action de plus.
    *   Si Apple baisse, le Delta passe à 0.5. La banque doit revendre 0.1 action.

**Conclusion paradoxale** : Pour se couvrir, la banque achète quand ça monte et vend quand ça baisse ("Buy High, Sell Low"). C'est le coût de la couverture (qui correspond exactement au Theta gagné par le temps).
