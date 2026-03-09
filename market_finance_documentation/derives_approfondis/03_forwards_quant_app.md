# 🧮 Module 03 — Forwards : Quant & Application

> **Objectif** : Savoir calculer le "Juste Prix" d'un Forward et monter une stratégie de couverture.

---

## Part 1 : Modèle de Pricing (Cost of Carry)

Pourquoi le prix Forward est-il différent du prix Spot ? À cause du **Temps**.

### La Formule Magique (Non-Arbitrage)

$$ F_0 = S_0 \times e^{(r - q)T} $$

*   $F_0$ : Prix Forward théorique.
*   $S_0$ : Prix Spot actuel.
*   $r$ : Taux d'intérêt sans risque (Coût de l'argent).
*   $q$ : Rendement de l'actif (Dividende pour une action, Taux étranger pour FX, Cost of storage pour matières premières).
*   $T$ : Temps en années.

### L'Intuition "Cash and Carry"
Imaginez deux façons d'avoir une action dans 1 an :
1.  **Stratégie Forward** : Je signe un contrat pour l'acheter dans 1 an à $F$. Je ne paie rien aujourd'hui.
2.  **Stratégie Spot** : J'emprunte de l'argent à la banque (taux $r$), j'achète l'action tout de suite ($S_0$). Je reçois les dividendes ($q$).

Pour qu'il n'y ait pas d'argent gratuit (arbitrage), les deux stratégies doivent avoir le même coût final.
*   Si le Forward est trop cher, j'achète le Spot et je vends le Forward (Arbitrage).

> **A noter** : Pour les matières premières (Or, Pétrole), $q$ est négatif (Coût de stockage). Le Forward est donc plus cher que le Spot (Contango).

---

## Part 2 : Application Pratique - Couverture Corporate 🏭

### Cas : Airbus (Importateur de pièces en Dollar)
*   **Problème** : Airbus est basé en Europe (coût en €) mais doit payer un fournisseur américain 10M $ dans 6 mois.
*   **Risque** : L'Euro s'effondre (le Dollar monte). La facture explose en Euros.
*   **Données** :
    *   Spot EUR/USD : 1.1000
    *   Taux EUR 6 mois : 3.0%
    *   Taux USD 6 mois : 5.0%

### 1. Calcul du Forward (Points de Swap)
Le Dollar rapporte plus (5%) que l'Euro (3%). Le Dollar Forward doit "dévaluer" pour compenser. (Théorie de la Parité des Taux).
$$ F = 1.10 \times \frac{1 + 3\% \times 0.5}{1 + 5\% \times 0.5} \approx 1.0890 $$

Le cours Forward est **1.0890**. (Les banques coteront environ -110 points de swap).

### 2. Mise en place
*   Aujourd'hui ($t=0$) : Airbus signe un Forward "Achat 10M $ vs Vente €" au cours 1.0890. Coût = 0€.
*   Dans 6 mois ($t=T$) : Airbus paie $ \frac{10,000,000}{1.0890} = 9,182,736 € $.

### 3. Résultat
Peu importe si le Spot dans 6 mois est à 1.00 ou 1.20, Airbus paiera exactement 9,182,736 €. La marge commerciale est sécurisée.
