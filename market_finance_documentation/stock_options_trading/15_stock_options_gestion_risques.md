# 🦅 Module Stock Options 15 — Gestion des Risques (Critical)

> **Objectif** : Survivre. Les options sont des produits à effet de levier. Une erreur peut raser un compte.

---

## 1. Le Gamma Risk (La Semaine de la Mort) ☠️

C'est la règle d'or des vendeurs d'options : **Fermez vos positions à 21 jours.**
Ne gardez **JAMAIS** une position courte jusqu'à la dernière semaine (7 jours).

### Pourquoi ?
*   Le **Gamma** mesure la vitesse de changement du Delta.
*   À l'approche de l'expiration, pour les options ATM (à la monnaie), le Gamma explose.
*   **Concrètement** :
    *   Lundi : Tout va bien, vous gagnez 500$.
    *   Mardi : Le marché bouge de 1%. Votre Delta passe de 0.10 à 0.90 en une seconde.
    *   Mercredi : Vous perdez 2000$.
    *   Jeudi : Panique.

Les pros appellent ça "Ramasser des pièces de monnaie devant un rouleau compresseur" (Picking pennies in front of a steamroller). La dernière semaine ne vaut pas le risque pour les quelques dollars de Theta restants.

---

## 2. Le Pin Risk (Le Vendredi Soir) 📌

Situation :
*   Vous êtes Short Put Strike 100$.
*   Vendredi à 21h59 (Clôture), l'action vaut **100.01$**.
*   Vous pensez être sauvé (OTM). Vous allez dormir tranquille.

**Problème** :
*   Le détenteur de l'option a jusqu'à 23h30 (After Hours) pour décider d'exercer ou non.
*   Si une news tombe à 22h05 et l'action chute à 99.50$... Il exerce.
*   Lundi matin, vous vous réveillez "Long 100 actions" acheté à 100$ alors que le marché est à 99$.

> **Solution** : Fermez TOUJOURS vos positions avant la clôture le jour de l'expiration. Ne laissez jamais le sort décider.

---

## 3. Margin Call & Leverage 📞

Les options permettent de contrôler 15,000$ d'actions avec 2,000$ de marge.
C'est génial quand on gagne.
C'est mortel quand on perd.

Si le marché va contre vous, le courtier (Broker) augmente la **Marge de Maintenance** requise.
*   Si `Valeur Liquidation < Marge Maintenance` : **Appel de Marge (Margin Call)**.
*   Si vous ne remettez pas de cash *immédiatement* (souvent < 1h), le broker liquide tout au pire prix possible.

---

## 4. La Règle PDT (Pattern Day Trader) 👮‍♂️

Spécifique aux comptes sur marge de moins de 25,000$ (Régulation US - FINRA).

*   Si vous faites plus de **3 Day Trades** (Achat + Vente de la même option dans la même journée) sur une période de 5 jours ouvrés...
*   Votre compte est **bloqué** (Flagged PDT). Vous ne pouvez plus ouvrir de nouvelles positions pendant 90 jours.
*   **Solution** :
    1.  Avoir > 25,000$.
    2.  Trader sur un compte Cash (pas de marge, mais règlement T+1).
    3.  Garder ses positions overnight (Swing Trading).

---

## Checklist de Survie

1.  [ ] Je ne vends pas d'options nues (Naked Calls) sur des Meme Stocks.
2.  [ ] Je ferme mes positions à 50% de profit ou à 21 jours de l'échéance.
3.  [ ] Je ne mets jamais plus de 5% de mon capital sur un seul trade.
4.  [ ] Je connais la date des Earnings et des Dividendes.
