# 🧪 Document 06 — Labo Interactif : Manipulations Avancées

> **Objectif** : Utiliser Docker non plus pour héberger des serveurs, mais comme **environnement de travail jetable**.
>
> **Quand l'utiliser ?**
> - Tester un script Python sans polluer son Windows.
> - Vérifier une commande Linux.
> - Déboguer une application.

---

## Exercice 0 : Le Test "Sanity" (Hello World) 👋

Avant de manipuler des outils complexes, assurons-nous que tout fonctionne avec l'image la plus simple du monde.

**C'est quoi ?** : Une image de quelques kilo-octets qui contient juste un petit programme compilé en C. Il affiche du texte et s'arrête.
**Utilité** : Vérifier que votre Docker est bien installé et qu'il peut contacter le Docker Hub.

### 0.1 Télécharger et Lancer
```bash
docker run hello-world
```

### 0.2 Ce qu'il se passe
1. Docker cherche l'image `hello-world:latest` localement.
2. S'il ne la trouve pas, il la télécharge (**pull**) depuis le registre.
3. Il crée un conteneur.
4. Il lance le programme à l'intérieur.
5. Le programme affiche "Hello from Docker!".
6. Le programme s'arrête.
7. Le conteneur s'éteint (statut `Exited`).

> **Peut-on "entrer" dedans ?**
> Non ! Essayez `docker run -it hello-world sh`. Ça plantera.
> Pourquoi ? Parce qu'il n'y a **rien** d'autre que le petit programme d'affichage. Pas de shell, pas de `ls`, pas de `cd`. C'est une image "scratch" (vide).

---

## Exercice 1 : Le bac à sable Python 🐍

Vous n'avez pas besoin d'installer Python sur votre ordinateur. Docker s'en charge.

### 1.1 Lancer un interpréteur Python (Le REPL)
```bash
# -it = interactif + tty (connecte votre clavier au conteneur)
# --rm = supprime le conteneur automatiquement quand on sort
docker run -it --rm python:3.12-slim
```
Vous êtes maintenant dans Python !
```python
>>> print("Hello from Docker!")
>>> import os
>>> os.uname()
>>> exit()
```
Une fois sorti (`exit()`), le conteneur a disparu (`--rm`). Propre. ✨

### 1.2 Lancer un Shell dans l'image Python
Parfois on ne veut pas lancer Python, mais "entrer" dans l'ordinateur qui contient Python.
```bash
docker run -it --rm python:3.12-slim bash
```
Vous êtes maintenant **root** dans une machine Linux.
```bash
# Vérifier la version
python --version

# Installer un truc au hasard
pip install requests

# Tester
python -c "import requests; print(requests.get('https://google.com').status_code)"

# Sortir
exit
```

---

## Exercice 2 : Alpine Linux et le Shell `sh` 🏔️

Alpine est une distribution minuscule. Elle n'a pas `bash` par défaut, mais `sh`.

### 2.1 L'erreur classique
```bash
docker run -it --rm alpine bash
```
> `docker: Error response from daemon: failed to create task for container: failed to create shim task: OCI runtime create failed: runc create failed: unable to start container process: exec: "bash": executable file not found in $PATH: unknown.`

Le message est clair : **bash n'existe pas**.

### 2.2 La correction
```bash
docker run -it --rm alpine sh
```
Maintenant ça marche. C'est un shell plus rudimentaire, mais suffisant.
```bash
# Vérifier la taille de l'OS (c'est minuscule !)
df -h
exit
```

---

## Exercice 3 : Les Variables d'Environnement à la volée ⚡

On peut injecter des configurations sans toucher à l'image.

```bash
# On injecte une variable SECRET_KEY
docker run -it --rm -e SECRET_KEY="azerty123" python:3.12-slim bash
```

Dans le conteneur :
```bash
echo $SECRET_KEY
python -c "import os; print(os.environ['SECRET_KEY'])"
```
C'est hyper utile pour tester des configurations de production (mots de passe BDD, clés API) en local.

---

## Exercice 4 : Modifier, Persister (ou pas) 💾

### 4.1 L'éphémère (Rappel)
```bash
docker run -it --name test-ecriture python:3.12-slim bash
```
Dans le conteneur :
```bash
touch /mon_fichier_precieux.txt
exit
```
Sur votre pc :
```bash
docker rm test-ecriture
```
Le fichier est **perdu à jamais**.

### 4.2 Monter un dossier local (Bind Mount)
C'est LA technique pour travailler. On partage un dossier de Windows avec le conteneur.

1. Créez un dossier `mon-projet` sur votre Bureau.
2. Créez un fichier `script.py` dedans :
   ```python
   print("Je suis exécuté depuis Docker !")
   ```
3. Ouvrez votre terminal dans ce dossier.
4. Lancez Python en lui "donnant" le dossier courant :

**Sur Windows (PowerShell) :**
```powershell
docker run -it --rm -v ${PWD}:/app -w /app python:3.12-slim python script.py
```
*(Explication : `-v ${PWD}:/app` monte le dossier actuel dans `/app` du conteneur. `-w /app` se place dans ce dossier)*

**Sur Mac/Linux :**
```bash
docker run -it --rm -v $(pwd):/app -w /app python:3.12-slim python script.py
```

Vous devriez voir : `Je suis exécuté depuis Docker !`

Modifiez `script.py` sur votre ordinateur (ajoutez un print). Relancez la commande Docker. Le changement est immédiat ! 🚀

---

## Exercice 5 : La commande "One-Shot" 🎯

Pas besoin d'entrer dans le conteneur pour lancer une commande.

```bash
# Afficher la date du conteneur
docker run --rm alpine date

# Lister les fichiers à la racine du conteneur
docker run --rm alpine ls -l /
```

C'est très utile pour utiliser des outils que vous n'avez pas (ex: `npm`, `composer`, `cargo`) sans les installer.

```bash
# Exemple : Utiliser Node.js sans installer Node
docker run --rm node:18-alpine node -e 'console.log(1+1)'
```

---

## Exercice 6 : Node.js - Exécuter du JavaScript sans Node 🟢

**Utilité** : Tester un bout de code JS, utiliser la console Node, ou lancer un projet sans polluer son système avec `node_modules`.

### 6.1 Mode Interactif (Console REPL)
```bash
docker run -it --rm node:20-slim
```
Vous êtes dans la console Node.js :
```javascript
> const os = require('os');
> os.freemem();
> [1, 2, 3].map(n => n * 2);
> .exit
```

### 6.2 Lancer un script JS
Créez un fichier `app.js` sur votre bureau :
```javascript
console.log("Hello from inside Node Container!");
```

Lancez-le avec Docker (en montant le dossier) :
**Windows (PowerShell)** :
```powershell
docker run -it --rm -v ${PWD}:/app -w /app node:20-slim node app.js
```

---

## Exercice 7 : Ubuntu - Le "Vrai" Linux 🐧

Alpine c'est bien, mais parfois il manque trop de choses (pas de `glibc`, commandes limitées). Ubuntu est l'image de référence pour un OS complet.

**Utilité** : Compiler du code C++, installer des paquets complexes, simuler un serveur de production standard.

### 7.1 Lancer Ubuntu
```bash
docker run -it --rm ubuntu:22.04 bash
```

### 7.2 Installer des paquets (`apt`)
Contrairement à Alpine (qui utilise `apk`), Ubuntu utilise `apt`.
```bash
# 1. Toujours mettre à jour les dépôts d'abord
apt-get update

# 2. Installer des outils (ex: curl, vim, git)
apt-get install -y curl git nano

# 3. Vérifier
curl --version
git --version
```

### 7.3 Pourquoi Ubuntu est plus gros ?
```bash
# Vérifier la taille (Ubuntu fait ~70-80Mo, Alpine ~5Mo)
df -h
```
Ubuntu vient avec beaucoup plus de librairies standards, ce qui le rend compatible avec presque tout, au prix de l'espace disque.

---
> 🎓 **Résumé** :
> - `docker run -it ... bash` (ou `sh`) : Pour explorer et bidouiller.
> - `--rm` : Indispensable pour ne pas laisser traîner des conteneurs "poubelle".
> - `-v ${PWD}:/app` : Pour connecter votre code local au moteur Docker.
> - **Alpine** pour la légèreté, **Ubuntu** pour la compatibilité, **Python/Node** pour les langages.
