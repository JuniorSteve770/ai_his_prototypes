# 🚀 Document 03 — Connexion Remote & Déploiement

> **Objectif** : Sortir de votre machine. Sauvegarder votre code sur GitHub/GitLab et apprendre à récupérer le code des autres.

---

## Partie 1 : Créer le Dépôt Distant (Remote) ☁️

1. Allez sur [GitHub](https://github.com) (ou GitLab).
2. Connectez-vous.
3. Cliquez sur le **+** en haut à droite > **New repository**.
4. Donnez-lui un nom (ex: `mon-projet-git`).
5. **IMPORTANT** : Ne cochez PAS "Add README", "Add .gitignore", etc. On veut un dépôt **vide** pour y envoyer notre projet local existant.
6. Cliquez sur "Create repository".

---

## Partie 2 : Lier le Local au Remote 🔗

GitHub vous affiche une page avec des commandes bizarres. Regardez la section **"…or push an existing repository from the command line"**.

Ça ressemble à ça :
```bash
git remote add origin https://github.com/VOTRE_PSEUDO/mon-projet-git.git
```

*   `remote add` : Ajouter un correspondant distant.
*   `origin` : C'est le petit nom standard qu'on donne au serveur principal. (On pourrait l'appeler "totoro", mais tout le monde utilise "origin").
*   L'URL : L'adresse de votre dépôt.

**Tapez cette commande dans votre terminal VS Code.**

Pour vérifier :
```bash
git remote -v
```
(Vous devriez voir les adresses de fetch et push).

---

## Partie 3 : Le Premier Push (Envoyer) 📤

C'est le moment de vérité. On envoie nos commits locaux vers le nuage.

```bash
git push -u origin main
```
*(Note : Si votre branche s'appelle `master`, remplacez `main` par `master`. Git moderne utilise `main` par défaut).*

*   `push` : Pousser/Envoyer.
*   `-u origin main` : On dit à Git "Lie ma branche `main` locale à la branche `main` de `origin`". Vous ne devrez taper le `-u` que la première fois.

Ensuite, pour vos futurs envois, juste :
```bash
git push
```

**Authentification** :
GitHub vous demandera sûrement de vous connecter. Une fenêtre navigateur va s'ouvrir, validez l'accès. C'est fait !

Allez sur la page GitHub et rafraîchissez (F5). **Votre code est là !** 🎉

---

## Partie 4 : Cloner un projet (Récupérer) 📥

Imaginez : Vous changez d'ordinateur, ou vous voulez travailler sur le projet de quelqu'un d'autre. Vous n'allez pas faire `init`. Vous allez **Cloner** (Copier depuis le nuage).

1. Sur GitHub, allez sur un dépôt (le vôtre ou un autre).
2. Cliquez sur le bouton vert **Code**.
3. Copiez l'URL (HTTPS).
4. Dans votre terminal (dans un dossier parent, pas DANS un projet git) :

```bash
git clone https://github.com/VOTRE_PSEUDO/mon-projet-git.git
```

Git télécharge tout : le code + l'historique complet (`.git`).

---

## Partie 5 : Le Cycle de Travail Complet 🔄

Voici votre routine quotidienne maintenant :

1.  J'arrive le matin, je récupère les nouveautés (au cas où un collègue a travaillé) :
    ```bash
    git pull
    ```
2.  Je travaille, je modifie des fichiers.
3.  Je valide localement :
    ```bash
    git add .
    git commit -m "Avancée sur le projet"
    ```
4.  J'envoie sur le serveur :
    ```bash
    git push
    ```

---

> 🏁 **Fin du Module 03**
> Votre code est sécurisé dans le cloud.
>
> **Nouveaux mots-clés :**
> *   `remote` : Le serveur distant.
> *   `push` : Envoyer (Upload).
> *   `pull` : Récupérer les mises à jour (Download + Merge).
> *   `clone` : Télécharger un projet complet pour la première fois.

👉 **Prochaine étape** : Travailler à plusieurs sans s'entretuer (Les Branches).
