# 🛠️ Document 05 — Outils d'Expert (Réparer & Optimiser)

> **Objectif** : Vous avez fait une erreur ? Vous voulez mettre votre travail de côté 5 minutes ? Voici votre trousse à outils de secours.

---

## 1. Annuler des choses : La commande `git reset` ↩️

Vous avez fait un commit, mais vous avez oublié un fichier, ou le code est buggé. Vous voulez "annuler" ce commit.

### Le Reset "Doux" (Soft)
Annule le dernier commit, mais **garde vos modifications** dans votre atelier (pour que vous puissiez corriger et recommitter).

```bash
git reset --soft HEAD~1
```
*(HEAD~1 signifie "1 cran avant la tête (le présent)").*

### Le Reset "Dur" (Hard) - ⚠️ DANGER
Annule le dernier commit ET **efface toutes vos modifications**. Retour total à l'état d'avant.

```bash
git reset --hard HEAD~1
```
*À utiliser seulement si vous voulez tout jeter à la poubelle.*

---

## 2. Mettre de côté : La commande `git stash` 📦

**Scénario** : Vous êtes en train de coder sur la branche `feature-A`. Votre patron arrive : "Bug critique en prod ! Réparez tout de suite !".
Mais votre travail actuel n'est pas fini ! Vous ne pouvez pas comitter un truc à moitié fait.

Solution : Le **Stash** (La remise).

1. Mettre votre travail en pause (dans un tiroir temporaire) :
   ```bash
   git stash
   ```
   Votre dossier redevient "propre" (comme au dernier commit).

2. Changez de branche, réparez le bug, committez.
3. Revenez sur votre branche `feature-A`.
4. Récupérez votre travail du tiroir :
   ```bash
   git stash pop
   ```

---

## 3. Corriger le dernier commit : `git commit --amend` ✏️

Vous venez de faire `git commit -m "C'est fini"`.
Et là... zut ! Vous avez fait une faute de frappe dans le message, ou oublié d'ajouter un fichier.

Pas besoin de reset.
1. Faites vos corrections (ajoutez le fichier oublié).
2. Tapez :
   ```bash
   git commit --amend
   ```
3. Git va ouvrir l'éditeur pour modifier le message si besoin, et remplacera le dernier commit par le nouveau. Ni vu, ni connu.

*Attention : Ne faites jamais ça si vous avez déjà Poussé (Push) le commit sur GitHub !*

---

## 4. Prendre un commit spécifique : `git cherry-pick` 🍒

**Scénario** : Vous avez codé une super fonction sur la branche `experimentale`. Vous ne voulez pas fusionner TOUTE la branche expérimentale, juste CETTE fonction précise (ce commit précis) vers `main`.

1. Trouvez l'ID du commit (Hash) avec `git log`. (Disons `a1b2c3d`).
2. Allez sur la branche `main`.
3. Picorez le commit :
   ```bash
   git cherry-pick a1b2c3d
   ```
Git va copier ce commit et l'appliquer ici.

---

## 5. Nettoyer l'historique : Le Rebase Interactif (Niveau Boss) 🧙‍♂️

Vos collugues n'ont pas besoin de voir vos 15 commits "correction", "oups", "re-correction". Vous voulez fusionner ces 3 commits en un seul propre avant de pousser.

```bash
git rebase -i HEAD~3
```
(Ouvre un éditeur où vous pouvez dire "squash" (fusionner) certains commits avec le précédent).

C'est puissant pour garder un historique limpide.

---

> 🏁 **Fin du Module 05**
> Vous avez les outils pour vous sortir de presque toutes les situations.
>
> **En Bref :**
> *   `reset --soft` : Annuler le commit, garder le code.
> *   `stash` : Mettre en pause.
> *   `commit --amend` : Corriger le petit dernier.
> *   `cherry-pick` : Voler un commit ailleurs.

👉 **Prochaine étape** : La pratique ! Le Cahier d'Exercices.
