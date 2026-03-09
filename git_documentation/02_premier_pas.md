# 🚜 Document 02 — Premiers Pas : Le Workflow Local

> **Objectif** : Maîtriser le cycle de vie de base (Modifier -> Ajouter -> Valider). C'est 90% de votre travail quotidien avec Git.

---

## Partie 1 : Initialiser un Projet 🎬

Pour que Git surveille un dossier, il faut le lui dire.

1. Créez un dossier vide (ex: `mon-projet-git`) et ouvrez-le dans VS Code.
2. Ouvrez le terminal intégré (Ctrl+` ou Terminal > New Terminal).
3. Tapez la commande magique :

```bash
git init
```

*   **Ce qui se passe** : Git crée un dossier caché `.git`. C'est là qu'il stocke toute l'historique. Ne touchez jamais à ce dossier caché !
*   Votre dossier est maintenant un **Repository** (Dépôt).

---

## Partie 2 : Les 3 Zones (Le Concept VITAL) 🚦

C'est LE truc à comprendre. Un fichier dans Git voyage entre 3 zones :

1.  **Working Directory (Atelier)** : Là où vous travaillez, modifiez, créez vos fichiers. (Vos fichiers normaux).
2.  **Staging Area (La Scène / Zone de Transit)** : La zone de préparation. Vous y mettez les fichiers que vous voulez inclure dans la prochaine photo.
3.  **Repository (L'Album Photo)** : L'historique validé et enregistré.

**Le Workflow "Mantra" :**
`Modifier` (Atelier) --> `git add` --> `Préparer` (Scène) --> `git commit` --> `Sauvegarder` (Album).

---

## Partie 3 : Pratique - Votre Premier Commit 📸

### Étape 1 : Créer un fichier
Créez un fichier `index.html` avec un peu de contenu.

### Étape 2 : Vérifier l'état (`status`)
C'est la commande que vous taperez le plus souvent. Elle vous dit "où en sont mes fichiers ?".

```bash
git status
```
Git vous dit : "Untracked files: index.html" (Fichier non suivi). Il est dans l'Atelier, Git ne le regarde pas encore.

### Étape 3 : Mettre sur scène (`add`)
On dit à Git : "Prépare ce fichier pour la photo".

```bash
git add index.html
```
Refaites un `git status`. Le fichier est vert. Il est dans la **Staging Area**.

> *Astuce : `git add .` ajoute TOUS les fichiers modifiés d'un coup.*

### Étape 4 : Valider la photo (`commit`)
On enregistre définitivement cette version. **Le message est obligatoire et important**.

```bash
git commit -m "Création du fichier index.html"
```
*   `-m` signifie "message".
*   Écrivez toujours au présent ou à l'impératif ("Ajout de..." ou "Add...").

Refaites `git status`. Git vous dit "nothing to commit, working tree clean". Tout est sauvegardé !

---

## Partie 4 : Voir l'Historique (`log`) 📜

Vous avez travaillé, fait 10 commits. Vous voulez voir l'histoire de votre projet.

```bash
git log
```

Vous verrez une liste avec :
*   L'ID du commit (Hash) : un code unique (ex: `a1b2c3d...`).
*   L'auteur.
*   La date.
*   Le message.

> *Version plus jolie en une ligne :*
> `git log --oneline`

---

## Partie 5 : Ignorer des fichiers (`.gitignore`) 🙈

On ne veut pas TOUT sauvegarder.
*   Fichiers temporaires.
*   Mots de passe (!).
*   Dossiers de dépendances lourds (`node_modules`).

**Comment faire ?**
1. Créez un fichier nommé exactement `.gitignore` à la racine.
2. Listez dedans ce que Git doit ignorer.

*Exemple de .gitignore :*
```text
# Ignorer les logs
*.log

# Ignorer le dossier des modules
node_modules/

# Ignorer les fichiers système Mac
.DS_Store
```

Une fois le `.gitignore` créé, Git fera comme si ces fichiers n'existaient pas.

---

> 🏁 **Fin du Module 02**
> Vous savez créer un historique local.
>
> **Commandes à retenir par cœur :**
> *   `git init` : Démarrer.
> *   `git status` : Vérifier.
> *   `git add .` : Préparer.
> *   `git commit -m "Message"` : Sauvegarder.
> *   `git log` : Voir l'historique.

👉 **Prochaine étape** : Envoyer tout ça sur internet (GitHub/GitLab) !
