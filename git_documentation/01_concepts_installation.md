# 🎓 Document 01 — Git : Les Fondations

> **Objectif** : Comprendre ce qu'est Git (sans maux de tête), pourquoi c'est un super-pouvoir indispensable, et préparer votre machine pour le décollage.

---

## Partie 1 : C'est quoi Git ? (Expliqué simplement) 🧠

Imaginez que vous écrivez un roman important.

### 1. Le Problème "Sans Git" ❌
Vous faites des sauvegardes manuelles :
*   `roman_final.doc`
*   `roman_v2.doc`
*   `roman_final_final_v3.doc`
*   `roman_vRAIMENT_final_corrige.doc`

**Les soucis :**
1. C'est le chaos.
2. Impossible de savoir ce qui a changé entre la V2 et la V3.
3. Si vous supprimez un paragraphe par erreur et sauvegardez, c'est perdu.
4. Travailler à deux sur le même fichier est impossible (qui a la bonne version ?).

### 2. La Solution "Avec Git" ✅
Git est une **Machine à Remonter le Temps** pour vos fichiers.

Chaque fois que vous atteignez une étape importante (une "Sauvegarde" ou un **Commit** en langage Git), Git prend une *photo* de tout votre projet.

*   📸 Photo 1 : Chapitre 1 écrit.
*   📸 Photo 2 : Correction des fautes.
*   📸 Photo 3 : Ajout du Chapitre 2.

**Les Super-Pouvoirs :**
1. **Retour vers le futur** : Vous pouvez revenir à la "Photo 1" n'importe quand.
2. **Mondes Parallèles (Branches)** : Vous voulez tester une fin alternative ? Vous créez une branche. Si ça ne plaît pas, on la coupe. Si ça plaît, on la fusionne avec l'histoire principale.
3. **Collaboration** : Tout le monde a la machine à remonter le temps. Git fusionne les travails de chacun intelligemment.

---

## Partie 2 : Git vs GitHub (Ne pas confondre !) 🤝

C'est la confusion n°1 des débutants.

| Outil | C'est quoi ? | Analogie |
| :--- | :--- | :--- |
| **Git** | Un logiciel installé sur **votre ordinateur**. Il gère vos versions localement. | C'est **votre appareil photo**. Vous prenez des clichés chez vous. |
| **GitHub** (ou GitLab) | Un site web qui héberge vos projets Git dans le nuage. | C'est **Instagram** (ou Google Photos). Vous y envoyez vos photos pour les partager et les sauvegarder. |

> **En résumé** : Vous utilisez Git (l'outil) pour travailler, et vous "poussez" (Push) votre travail sur GitHub (le site) pour le sauvegarder.

---

## Partie 3 : Installation 🛠️

### 3.1 Vérifier si vous l'avez déjà
Ouvrez un terminal (PowerShell sur Windows, Terminal sur Mac/Linux) et tapez :
```bash
git --version
```
Si vous voyez `git version 2.x.x`, c'est gagné ! Passez à la partie 4.

### 3.2 Installer Git

#### 🪟 Windows
1. Téléchargez l'installateur sur [git-scm.com](https://git-scm.com/download/win).
2. Lancez l'installation (Laissez toutes les options par défaut, faites juste "Suivant" partout).

#### 🍎 Mac
Si vous n'avez pas Git, le mac vous proposera de l'installer en tapant `git --version`. Sinon, téléchargez [l'installateur](https://git-scm.com/download/mac).

#### 🐧 Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install git
```

---

## Partie 4 : La Première Configuration (Obligatoire !) ⚙️

Git a besoin de savoir **qui** prend les photos (Commits). C'est comme signer votre œuvre.

Dans votre terminal, tapez ces deux commandes (avec VOS infos) :

```bash
# 1. Votre nom (qui apparaîtra dans l'historique)
git config --global user.name "Jean Dupont"

# 2. Votre email (le même que celui de votre compte GitHub/GitLab idéalement)
git config --global user.email "jean.dupont@email.com"
```

**Vérifier que c'est bon :**
```bash
git config --global --list
```

---

## Partie 5 : Votre IDE (Visual Studio Code)

Même si nous allons apprendre les commandes (c'est vital pour comprendre), **VS Code** possède une interface Git géniale.
1. Ouvrez VS Code.
2. L'icône "Source Control" (le graphe avec trois ronds) dans la barre de gauche, c'est Git !

---

> 🏁 **Fin du Module 01**
> Vous avez Git installé et configuré. Votre machine à remonter le temps est prête.
>
> 👉 **Prochaine étape** : Créer votre premier projet et faire votre premier voyage dans le temps (`init`, `add`, `commit`).
