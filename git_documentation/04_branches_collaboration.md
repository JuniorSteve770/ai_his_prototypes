# 🌿 Document 04 — Branches & Collaboration

> **Objectif** : Ne jamais casser le code qui marche (`main`). Travailler en parallèle sur des fonctionnalités et les fusionner proprement.

---

## Partie 1 : Le Concept des Branches 🌳

Par défaut, vous êtes sur la branche `main` (ou `master`). C'est la ligne de temps officielle, la version "en prod" de votre application.

**La Règle d'Or** : On ne touche JAMAIS directement à `main` pour développer une nouveauté.

On crée une branche (un univers parallèle) pour chaque tâche :
*   Branche `feature-login` : Pour coder la page de connexion.
*   Branche `fix-bug-header` : Pour réparer le menu.

Si vous cassez tout sur `feature-login`, `main` reste propre. Les utilisateurs ne voient rien.

---

## Partie 2 : Gérer les Branches 🎮

### 1. Créer et Changer de branche

```bash
# Créer une branche
git branch nouvelle-fonction

# Basculer dessus (entrer dans l'univers parallèle)
git checkout nouvelle-fonction
# OU (version moderne)
git switch nouvelle-fonction
```

> *Raccourci pro (Créer + Basculer d'un coup) :*
> `git checkout -b nouvelle-fonction`

Vous êtes maintenant sur la nouvelle branche. Tout ce que vous committez ici reste ICI.

### 2. Travailler

Faites des modifs, ajoutez un fichier.
```bash
git add .
git commit -m "Ajout de la fonction X"
```
Votre branche `nouvelle-fonction` a avancé. `main` n'a pas bougé.

### 3. Revenir sur Main

```bash
git checkout main
```
Regardez vos fichiers : Les modifs de la nouvelle fonction ont disparu ! C'est normal, elles sont dans l'autre univers.

---

## Partie 3 : La Fusion (Merge) 🧬

Votre fonctionnalité est finie et testée. Vous voulez la ramener dans `main`.

1. Placez-vous sur la branche qui reçoit (donc `main`) :
   ```bash
   git checkout main
   ```
2. Fusionnez l'autre branche :
   ```bash
   git merge nouvelle-fonction
   ```

Git va intégrer ("replay") les changements de `nouvelle-fonction` dans `main`.

---

## Partie 4 : Les Conflits (Pas de panique !) ⚔️

Si deux personnes modifient **la même ligne** du **même fichier** différemment, Git ne peut pas décider qui a raison. Il déclare un **CONFLIT**.

Lors du `merge`, Git vous dira : `CONFLICT (content): Merge conflict in fichier.txt`.

**Comment résoudre ?**
1. Ouvrez le fichier concerné dans VS Code.
2. Vous verrez des marqueurs bizarres :
   ```text
   <<<<<<< HEAD
   Code dans main (ce qu'on a déjà)
   =======
   Code dans nouvelle-fonction (ce qui arrive)
   >>>>>>> nouvelle-fonction
   ```
3. VS Code vous propose des boutons : "Accept Current Change", "Accept Incoming Change", ou vous modifiez le texte manuellement pour garder le meilleur des deux.
4. Une fois nettoyé (plus de `<<<` `===` `>>>`), sauvegardez.
5. Finissez la fusion :
   ```bash
   git add .
   git commit -m "Résolution du conflit"
   ```

---

## Partie 5 : Le Workflow Collaboratif (GitHub Flow) 🌐

En équipe, on ne fait pas de `git merge` localement. On passe par GitHub/GitLab pour la revue de code.

**Le Cycle Pro :**

1.  **Local** : Je crée ma branche `feature-xyz`. `git checkout -b feature-xyz`.
2.  **Local** : Je travaille et je commit.
3.  **Push** : J'envoie ma BRANCHE sur le serveur (pas sur main).
    ```bash
    git push -u origin feature-xyz
    ```
4.  **GitHub** : Je vais sur le site. GitHub voit ma branche et propose : **"Compare & Pull Request"**.
5.  **Pull Request (PR)** : Je crée une demande de fusion.
    *   Mes collègues peuvent lire mon code, commenter, demander des corrections.
    *   Une fois validé, on clique sur **"Merge Pull Request"** sur le site.
6.  **Local** : Je mets à jour mon `main` local.
    ```bash
    git checkout main
    git pull origin main
    ```
    (Maintenant, mon `main` local contient ma feature).

---

> 🏁 **Fin du Module 04**
> Vous savez travailler proprement avec des branches.
>
> **Résumé des commandes :**
> *   `git checkout -b ma-branche` : Créer et aller sur une branche.
> *   `git switch main` : Revenir au début.
> *   `git merge ma-branche` : Fusionner (en local).
> *   `git push origin ma-branche` : Envoyer une branche pour une Pull Request.

👉 **Prochaine étape** : Les outils d'expert pour réparer les bêtises.
