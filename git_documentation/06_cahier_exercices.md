# 🏋️ Document 06 — Cahier d'Exercices Progressifs

> **Objectif** : Transformer la théorie en mémoire musculaire. Faites ces exercices dans l'ordre.

---

## Niveau 1 : Le Padawan Local 🧘
**Objectif** : `init`, `add`, `commit`.

1.  Créez un dossier `exercice-git-1`.
2.  Initialisez git dedans.
3.  Créez un fichier `hobbies.txt` avec 3 hobbies.
4.  Faites un commit "Ajout de mes hobbies".
5.  Modifiez le fichier pour ajouter un 4ème hobby.
6.  Faites un commit "Mise à jour hobbies".
7.  Affichez l'historique (`log`) pour voir vos deux exploits.

---

## Niveau 2 : L'Explorateur Distant 📡
**Objectif** : `remote`, `push`.

*Prérequis : Avoir fait le Niveau 1.*

1.  Allez sur GitHub/GitLab.
2.  Créez un NOUVEAU dépôt vide `mon-exercice-1` (Sans README !).
3.  Liez votre dossier local `exercice-git-1` à ce dépôt distant (Commandes `remote add`...).
4.  Poussez votre code (`push`).
5.  Vérifiez sur GitHub que votre fichier `hobbies.txt` est bien là.

---

## Niveau 3 : Le Multivers (Branches) 🌌
**Objectif** : `branch`, `checkout`, `merge`.

1.  Dans le même projet, créez une branche `couleur`.
2.  Basculez dessus.
3.  Créez un nouveau fichier `couleur.txt` écrivez "Rouge" dedans.
4.  Committez ce fichier sur la branche `couleur`.
5.  Revenez sur `main`.
6.  Vérifiez que `couleur.txt` a disparu.
7.  Fusionnez (`merge`) la branche `couleur` dans `main`.
8.  Vérifiez que `couleur.txt` est apparu.
9.  Poussez le tout sur GitHub.

---

## Niveau 4 : Le Diplomate (Conflits) ⚔️
**Objectif** : Créer et résoudre un conflit intentionnellement.

1.  Sur `main`, modifiez `couleur.txt`. Remplacez "Rouge" par "Bleu". Committez.
2.  Créez une branche `test-conflit`. Basculez dessus.
3.  **Attention, ruse** : La branche a démarré... depuis "Bleu" (car créée après le commit). Ce n'est pas ce qu'on veut pour l'exercice.
    *   *Alternative pour simuler* : Modifiez `couleur.txt` en mettant "Vert". Committez.
4.  Revenez sur `main`. Modifiez `couleur.txt` en mettant "Jaune". Committez.
    *   Résultat : Sur `test-conflit` on a "Vert". Sur `main` on a "Jaune", à la même ligne.
5.  Tentez de fusionner `test-conflit` dans `main`.
    *   💥 **CONFLIT !**
6.  Ouvrez VS Code. Choisissez "Jaune" (ou "Vert", ou les deux). Nettoyez les chevrons `<<< >>>`.
7.  Committez la résolution ("Fix conflit").

---

## Niveau 5 : Le Sauveteur (Stash & Reset) 🚑

1.  Modifiez `hobbies.txt` (écrivez n'importe quoi). Ne committez PAS.
2.  Simulez une urgence : Mettez ça dans le `stash`. (`git status` doit être propre).
3.  Récupérez le travail du `stash`.
4.  Créez un fichier `erreur.txt`. Committez-le "Oups erreur".
5.  Utilisez `git reset --soft HEAD~1` pour annuler ce commit mais garder le fichier.
6.  Supprimez le fichier manuellement.
7.  Vérifiez que `git status` est propre.

---

## Niveau 6 (Boss Final) : Le Workflow GitHub Complet 🏆

1.  Clonez un DEUXIÈME dossier de votre projet dans un autre répertoire (simulez l'ordinateur de votre collègue). Dossier `collègue`.
2.  Dans le premier dossier (`moi`), faites une modif, committez, poussez.
3.  Allez dans le dossier `collègue`. Essayez de modifier et pousser la MÊME ligne.
4.  Git va refuser le push ("rejected - fetch first").
5.  Faites un `git pull` pour récupérer le travail de `moi`.
6.  Gérez le conflit si besoin.
7.  Poussez la version finale.

---

# ✅ Corrigés des Exercices

> **Attention** : Essayez d'abord sans regarder ! Le copier-coller n'apprend rien.

## 🟢 Corrigé Niveau 1 (Local)

```bash
mkdir exercice-git-1
cd exercice-git-1
git init
echo "- Guitare > hobbies.txt
echo "- Code" >> hobbies.txt
echo "- Pizza" >> hobbies.txt
git add hobbies.txt
git commit -m "Ajout de mes hobbies"
echo "- Dormir" >> hobbies.txt
git add hobbies.txt
git commit -m "Mise à jour hobbies"
git log --oneline
```

## 🔵 Corrigé Niveau 2 (Remote)

```bash
# (Après avoir créé le repo sur GitHub)
git remote add origin https://github.com/VOTRE_USER/mon-exercice-1.git
git branch -M main
git push -u origin main
```

## 🟣 Corrigé Niveau 3 (Branches)

```bash
git checkout -b couleur
echo "Rouge" > couleur.txt
git add couleur.txt
git commit -m "Ajout couleur rouge"
git checkout main
ls # (couleur.txt n'est pas là)
git merge couleur
ls # (couleur.txt est là)
git push
```

## 🟠 Corrigé Niveau 4 (Conflits)

```bash
# Préparation
git checkout main
echo "Bleu" > couleur.txt
git commit -am "Modif Bleu"

# Création du conflit
git checkout -b test-conflit
echo "Vert" > couleur.txt
git commit -am "Modif Vert"

git checkout main
echo "Jaune" > couleur.txt
git commit -am "Modif Jaune"

# Tentative de fusion
git merge test-conflit
# -> CONFLICT (content): Merge conflict in couleur.txt

# Résolution (Dans VS Code, choisir "Jaune" par exemple)
# Une fois le fichier nettoyé et sauvegardé :
git add couleur.txt
git commit -m "Fix conflit couleur"
```

## 🔴 Corrigé Niveau 5 (Stash & Reset)

```bash
# Stash
echo "brouillon" >> hobbies.txt
git stash
git status # (Propre)
git stash pop # (Le brouillon revient)

# Reset
touch erreur.txt
git add erreur.txt
git commit -m "Oups erreur"
git reset --soft HEAD~1
# (Le commit a disparu, mais erreur.txt est toujours là, en vert dans le staging)
rm erreur.txt
git status
```

## ⚫ Corrigé Niveau 6 (Boss Final)

```bash
# Simulation du collègue
cd ..
git clone https://github.com/VOTRE_USER/mon-exercice-1.git collegue

# Retour chez moi
cd exercice-git-1
echo "Modif Moi" >> hobbies.txt
git commit -am "Ma modif"
git push

# Chez le collègue
cd ../collegue
echo "Modif Collegue" >> hobbies.txt
git commit -am "Modif collegue"
git push
# -> REJETÉ ! (error: failed to push some refs...)

# La solution
git pull
# -> Merge conflict in hobbies.txt
# (Réglez le conflit dans VS Code : gardez les deux lignes par exemple)
git commit -am "Fusion travail collègue"
git push # (Ça marche !)
```
