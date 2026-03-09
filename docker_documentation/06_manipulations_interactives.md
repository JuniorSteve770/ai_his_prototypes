# 🧪 Document 06 — Labo Interactif : Manipulations Avancées

> **Objectif** : Utiliser Docker non plus seulement pour héberger des serveurs, mais comme **environnement de travail jetable**. Ce guide vous donne les "Super-Pouvoirs" du développeur Docker.

---

## Partie 1 : Théorie - L'Univers des Images Docker 🌌

Avant de manipuler, il est crucial de comprendre ce qu'est réellement ce "paquet" que l'on appelle une Image.

### 1.1 L'Architecture Client-Serveur (Le Moteur)

Contrairement à un logiciel classique, Docker est divisé en deux :

1. **Le Client (CLI)** : C'est votre terminal (`docker run...`). Il ne fait "rien" d'autre qu'envoyer des ordres.
2. **Le Démon (Server)** : C'est le moteur caché en arrière-plan (service Windows/Linux). C'est lui qui **construit**, **exécute** et **distribue** les conteneurs.
   * *Analogie* : Vous (Client) commandez une pizza par téléphone. Le restaurant (Démon) la cuisine et la livre.
3. Le "Docker Hub" est le magasin d'applications avec tout les Images.

### 1.2 Anatomie d'une Image (Les "Layers") 🧅

Une image n'est pas un fichier unique (comme un `.iso`). C'est un empilement de **couches (layers)** en lecture seule.

* **Layer 1** : L'OS de base (ex: Ubuntu).
* **Layer 2** : Ajout de Python.
* **Layer 3** : Ajout de votre code.

**Pourquoi c'est génial ?**

* **Le Cache** : Si vous avez 10 images basées sur Ubuntu, Docker ne télécharge (et ne stocke) la couche Ubuntu qu'une seule fois. Gain de place énorme !
* **La Vitesse** : Télécharger une mise à jour de votre app ne prend que quelques secondes car on ne télécharge que la dernière couche (votre code), pas tout l'OS.

### 1.3 La Chaîne de Confiance (D'où viennent-elles ?) 🛡️

Le "Docker Hub" est le magasin d'applications. Il y a trois rayons :

1. **Images Officielles (Official Library)** :
   * *Exemple* : `python`, `node`, `postgres`, `ubuntu`.
   * *Sécurité* : Maintenues par Docker et les éditeurs officiels. Scannées contre les vulnérabilités. **À privilégier absolument.**
2. **Images Vérifiées (Verified Publisher)** :
   * *Exemple* : `bitnami/mongodb`, `jenkins/jenkins`.
   * *Sécurité* : Entreprises tierces de confiance qui paient pour être certifiées. Très sûr.
3. **Images Communautaires (User Repositories)** :
   * *Exemple* : `kevin93/super-app-crypto`.
   * *Sécurité* : **Danger ⚠️**. N'importe qui peut mettre n'importe quoi (virus, mineurs de crypto). Ne les utilisez jamais en entreprise sans inspecter le `Dockerfile`.

### 1.4 Les Grandes Familles d'Images

Choisir la bonne image est le premier travail de l'ingénieur Docker.

1. **Les OS "Bare Metal"** :
   * `ubuntu`, `debian` : Lourd (~80Mo) mais standard. Pour la compatibilité.
   * `alpine` : Minuscule (~5Mo). Sécurisé par design. **Le standard moderne.**
2. **Les Runtimes (Langages)** :
   * `python:3.11-slim` : Contient Debian + Python.
   * `node:20-alpine` : Contient Alpine + Node.js.
3. **Les Services (Apps)** :
   * `nginx`, `redis`, `mysql` : Prêts à l'emploi. Juste à configurer.
4. **Les Outils (Utilitaires)** :
   * `busybox`, `curl` : Juste un binaire pour dépanner ou faire une requête.

---

## Partie 2 : Le Labo Pratique 🔬

### Exercice 0 : Le Test "Sanity" (Hello World) 👋

> **Concept Clé** : *Le conteneur éphémère.* Il fait une tâche et meurt.

**Scénario Vie Réelle** : Vous venez d'installer Docker sur un nouveau serveur. C'est la première chose à lancer pour vérifier que tout est OK (réseau, démon, droits).

```bash
docker run hello-world
```

**Que s'est-il passé ?**

1. Docker a cherché l'image `hello-world` localement.
2. S'il ne l'a pas trouvée, il l'a téléchargée depuis le Hub (`Pulling`).
3. Il a créé un conteneur.
4. Le conteneur a affiché son message.
5. Le conteneur s'est éteint immédiatement car sa tâche était finie.

**Vérification :**
Listez tous les conteneurs (même éteints) pour le voir :

```bash
docker ps -a
```

---

### Exercice 1 : Le Bac à Sable Python 🐍

> **Concept Clé** : *L'environnement isolé.*

**Scénario Vie Réelle** : Vous voulez tester une librairie Python récente, mais vous ne voulez pas casser votre installation Python locale stable.

```bash
docker run -it --rm python:3.12-slim
```

Dans ce terminal Python :

```python
import os
print("Je suis dans Docker !")
exit() # Pour sortir
```

**Explication des flags :**

* `-i` (Interactive) : Garde l'entrée standard ouverte (pour taper au clavier).
* `-t` (TTY) : Simule un "vrai" terminal (pour avoir l'invite de commande `>>>`).
* `--rm` : **Nettoyage automatique**. Dès que vous sortez, le conteneur est supprimé.

**Vérification :**
Après avoir quitté (`exit()`), faites `docker ps -a`. Le conteneur python a disparu ! C'est la magie du `--rm`.

---

### Exercice 2 : Alpine Linux et le Shell `sh` 🏔️

> **Concept Clé** : *Le Minimalisme.* Faire plus avec moins.

**Scénario Vie Réelle** : En production, chaque Mo compte (stockage, bande passante, surface d'attaque). Alpine est la base de 80% des images professionnelles.

```bash
docker run -it --rm alpine sh
```

**Attention** : Pas de `bash` ici, seulement `sh` (Shell standard).

**Manipulation : Installation de paquets**
Alpine utilise `apk` (Alpine Package Keeper) au lieu de `apt`.

```bash
/ # apk update
/ # apk add curl
/ # curl google.com
```

**Test de l'éphémère :**

1. Créez un fichier : `touch important.txt`
2. Quittez : `exit`
3. Relancez la même commande : `docker run -it --rm alpine sh`
4. Vérifiez : `ls`
5. **Le fichier a disparu !** Chaque `run` crée un conteneur neuf.

---

### Exercice 3 : Les Variables d'Environnement ⚡

> **Concept Clé** : *La Configuration Dynamique.* (The Twelve-Factor App).

**Scénario Vie Réelle** : Une application a besoin d'un mot de passe de base de données. On ne le met JAMAIS dans l'image. On le passe au lancement.

```bash
docker run -it --rm -e APP_ENV="production" -e API_KEY="secret123" alpine sh
```

**Vérification dans le conteneur :**

```bash
/ # env
/ # echo $API_KEY
```

C'est ainsi qu'on configure les conteneurs sans modifier leur code.

---

### Exercice 4 : Le "Bind Mount" (Pont Hôte-Conteneur) 🌉

> **Concept Clé** : *La Persistance et le Développement.*

**Scénario Vie Réelle** : Vous développez un script. Vous modifiez le code sur Windows avec VS Code, et vous l'exécutez dans un conteneur Linux identique à la production.

**Commande (PowerShell)** :

```powershell
# On monte le dossier courant (${PWD}) dans le dossier /data du conteneur
docker run -it --rm -v ${PWD}:/data alpine sh
```

**Manipulation (Insertion/Extraction) :**

1. Dans le conteneur :
   ```bash
   cd /data
   ls
   # Créez un fichier depuis Linux
   echo "Bonjour de Docker" > coucou_docker.txt
   ```
2. Sur votre Windows :
   Allez voir dans votre dossier. Le fichier `coucou_docker.txt` est apparu !
3. Modifiez le fichier sur Windows avec le Bloc-notes.
4. Relisez-le dans le conteneur : `cat coucou_docker.txt`.
   La modification est immédiate.

C'est LE mécanisme pour développer. Le code est sur l'hôte, l'exécution est dans le conteneur.

---

### Exercice 5 : La Commande "One-Shot" 🎯

> **Concept Clé** : *L'Outil sans Installation.*

**Scénario Vie Réelle** : Vous devez compiler un projet Node.js (`npm install`) mais vous n'avez pas Node installé sur votre machine (et vous n'en voulez pas).

```bash
# Exemple : Utiliser npm sans installer Node
# -w /app : Définit le dossier de travail par défaut
docker run --rm -v ${PWD}:/app -w /app node:20-alpine npm init -y
```

Le fichier `package.json` est créé sur votre PC ! Docker a agi comme un simple binaire.

**Autre exemple (Python script) :**
Si vous avez un script `mon_script.py` dans le dossier courant :

```bash
docker run --rm -v ${PWD}:/code -w /code python:3.12-slim python mon_script.py
```

---

### Exercice 6 : Node.js Interactif 🟢

> **Concept Clé** : *Le Runtime.*

**Scénario Vie Réelle** : Tester rapidement une regexp ou une fonction JS.

```bash
# REPL interactif
docker run -it --rm node:20-slim
```

Vous êtes dans un shell Node.js. Tapez `console.log("Test")` ou `process.version`.

---

### Exercice 7 : Ubuntu - Le "Vrai" Linux 🐧

> **Concept Clé** : *La Compatibilité Standard.*

**Scénario Vie Réelle** : Vous devez compiler un logiciel qui a besoin de librairies C complexes (`glibc`) qui n'existent pas sous Alpine.

```bash
docker run -it --rm ubuntu:22.04 bash
```

**Manipulation :**
Ici, on utilise `apt` (Debian/Ubuntu).

```bash
apt-get update && apt-get install -y iputils-ping
ping google.com
```

---

### Exercice 8 : BusyBox - Le Couteau Suisse 🛠️

> **Concept Clé** : *L'Outillage Embarqué.*

**Scénario Vie Réelle** : Un conteneur ne répond plus. Vous voulez vérifier s'il a accès à internet ou si son disque est plein. BusyBox est l'outil de diagnostic parfait.

```bash
docker run -it --rm busybox sh
```

Il contient tout : `vi`, `wget`, `telnet`, `nslookup`, `ping`... dans une image de 1 Mo !

---

### Exercice 9 : Visualiser les Changements (`diff`) 🕵️‍♂️

> **Concept Clé** : *La Couche Inscriptible (Writable Layer).*

**Scénario Vie Réelle** : Votre conteneur a grossi anormalement ou se comporte bizarrement. A-t-il été piraté ? Un log remplit-il le disque ?

1. Lancer un conteneur en arrière-plan :
   ```bash
   docker run -d --name observateur alpine sleep 1000
   ```
2. Modifier des choses dedans :
   ```bash
   docker exec observateur touch /virus.exe
   docker exec observateur rm /etc/hostname
   ```
3. **La Révélation** :
   ```bash
   docker diff observateur
   ```

   * `A` (Added) : /virus.exe
   * `D` (Deleted) : /etc/hostname
   * `C` (Changed) : Fichiers modifiés

---

### Exercice 10 : Transférer des Fichiers (`cp`) 📦

> **Concept Clé** : *L'Exfiltration et l'Injection.*

**Scénario Vie Réelle** : Votre base de données en conteneur ne démarre plus. Vous devez absolument récupérer le fichier de données avant de supprimer le conteneur. Ou vous devez injecter un fichier de config.

1. **Extraction (Conteneur vers Hôte)** :
   Créer une donnée fictive :

   ```bash
   docker exec observateur sh -c "echo 'Donnees vitales' > /backup.sql"
   ```

   Récupérer :

   ```bash
   docker cp observateur:/backup.sql ./sauvegarde.sql
   ```
2. **Injection (Hôte vers Conteneur)** :
   Créer un fichier local :

   ```powershell
   echo "Config secrete" > config.ini
   ```

   L'envoyer dans le conteneur :

   ```bash
   docker cp ./config.ini observateur:/tmp/config.ini
   ```

   Vérifier :

   ```bash
   docker exec observateur cat /tmp/config.ini
   ```

**Note importante** : `docker cp` fonctionne même si le conteneur est éteint (Stopped) !

---

### Exercice 11 (Nouveau) : Les Logs (`logs`) 📜

> **Concept Clé** : *L'Observabilité.*

**Scénario Vie Réelle** : Vous avez lancé un serveur web en arrière-plan (`-d`). Il ne marche pas. Comment savoir pourquoi sans écran ?

1. Lancer un processus qui parle tout seul :

   ```bash
   docker run -d --name bavard alpine sh -c "while true; do echo 'Il est $(date)'; sleep 2; done"
   ```
2. Voir ce qu'il dit :

   ```bash
   docker logs bavard
   ```
3. Options utiles :

   * `--tail 5` : Voir seulement les 5 dernières lignes.
   * `-f` (Follow) : Suivre en direct (comme un stream).
   * `-t` (Timestamps) : Ajouter l'heure précise sur chaque ligne.

   ```bash
   docker logs -f -t --tail 5 bavard
   ```

---

### Exercice 12 (Nouveau) : Monitoring en Temps Réel (`stats`) 📊

> **Concept Clé** : *La Consommation de Ressources.*

**Scénario Vie Réelle** : Votre serveur est lent. Est-ce que Docker consomme tout le CPU ?

1. Lancer :
   ```bash
   docker stats
   ```

   Vous voyez un tableau de bord en direct (CPU %, MEM %, I/O).
2. C'est le "Gestionnaire de tâches" de Docker.

---

### Exercice 13 (Nouveau) : Sauvegarder l'état (`commit`) 📸

> **Concept Clé** : *Le Snapshot (Image depuis Conteneur).*

**Scénario Vie Réelle** : Vous avez passé 1 heure à configurer manuellement un conteneur Ubuntu interactif (installé Vim, Git, réglé des configs). Vous voulez en faire une image pour ne pas tout refaire.
*(Note : En vrai, on préfère utiliser un Dockerfile, mais `commit` dépanne).*

1. Lancez Ubuntu et installez Git :

   ```bash
   docker run -it --name mon-dev ubuntu bash
   apt-get update && apt-get install -y git
   exit
   ```

   Le conteneur est éteint, mais existe encore (`docker ps -a` pour vérifier).
2. Transformez ce conteneur éteint en nouvelle image :

   ```bash
   docker commit mon-dev mon-ubuntu-git
   ```
3. Vérifiez l'historique de votre création :

   ```bash
   docker history mon-ubuntu-git
   ```
4. Utilisez votre nouvelle image :

   ```bash
   docker run -it --rm mon-ubuntu-git git --version
   ```

   Git est déjà là ! 🎉

---

### Exercice 14 (Bonus) : Le Grand Nettoyage 🧹

> **Concept Clé** : *L'Hygiène du Système.*

A force de jouer, on accumule des conteneurs éteints et des images inutiles.

1. Supprimer un conteneur forcé (`-f`) :

   ```bash
   docker rm -f observateur bavard mon-dev
   ```
2. Supprimer une image :

   ```bash
   docker rmi mon-ubuntu-git
   ```
3. **L'Arme Nucléaire** (A utiliser avec précaution) :
   Nettoyer tout ce qui ne sert pas (conteneurs éteints, réseaux inutilisés, images sans nom).

   ```bash
   docker system prune
   ```

---

> 🎓 **Résumé Final** :
> Vous maîtrisez maintenant le **cycle de vie interactif** :
>
> - **Lancer** (`run`, `-it`, `-d`, `--rm`, `-v`, `-e`)
> - **Observer** (`logs`, `stats`, `diff`)
> - **Interagir** (`exec`, `cp`)
> - **Sauvegarder** (`commit`)
> - **Nettoyer** (`rm`, `rmi`, `prune`)
