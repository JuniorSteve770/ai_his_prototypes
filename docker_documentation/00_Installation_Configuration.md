# 🛠️ Document 0 — Guide d'Installation et Configuration Docker

> Ce guide détaille les étapes d'installation de Docker sur les différents systèmes d'exploitation (Windows, macOS, Linux) ainsi que les configurations post-installation recommandées et le premier lancement de conteneur.

---

## Table des matières

1. [Pré-requis](#1-pré-requis)
2. [Installation sur Windows (via WSL2)](#2-installation-sur-windows-via-wsl2)
3. [Installation sur macOS (Intel & Apple Silicon)](#3-installation-sur-macos-intel--apple-silicon)
4. [Installation sur Linux (Ubuntu/Debian)](#4-installation-sur-linux-ubuntudebian)
5. [Configuration Post-Installation](#5-configuration-post-installation)
6. [Premier Lancement : Hello World](#6-premier-lancement--hello-world)
7. [Dépannage courant](#7-dépannage-courant)

---

## 1. Pré-requis

Avant de commencer, assurez-vous de disposer des droits d'administrateur sur votre machine et d'une connexion internet stable pour télécharger les paquets.

- **Windows** : Windows 10 (Build 19043 ou plus récent) ou Windows 11. La virtualisation doit être activée dans le BIOS.
- **macOS** : macOS version 11 (Big Sur) ou plus récent. 4 Go de RAM minimum recommandés.
- **Linux** : Une distribution 64-bit supportée (Ubuntu, Debian, Fedora, CentOS, etc.).

---

## 2. Installation sur Windows (via WSL2)

La méthode recommandée pour Windows est d'utiliser **Docker Desktop** avec le backend **WSL 2** (Windows Subsystem for Linux). Cela offre des performances bien supérieures à l'ancienne virtualisation Hyper-V.

### Étape 2.1 : Activer WSL 2

1. Ouvrez **PowerShell** en tant qu'administrateur.
2. Exécutez la commande suivante pour tout installer en une fois (si vous n'avez jamais installé WSL) :
   ```powershell
   wsl --install
   ```
   *Si WSL est déjà installé mais en version 1, mettez-le à jour : `wsl --update`*

3. **Redémarrez votre ordinateur**.
4. Au redémarrage, une fenêtre Ubuntu (ou la distribution par défaut) devrait s'ouvrir pour finaliser l'installation (création d'un nom d'utilisateur et mot de passe UNIX). Donnez un nom simple (ex: `dev`) et un mot de passe dont vous vous souviendrez.

### Étape 2.2 : Installer Docker Desktop

1. Téléchargez **Docker Desktop for Windows** depuis le [site officiel](https://www.docker.com/products/docker-desktop/).
2. Lancez l'installateur `Docker Desktop Installer.exe`.
3. Lors de l'installation, assurez-vous que l'option **"Use WSL 2 instead of Hyper-V"** est cochée (c'est le cas par défaut).
4. Une fois l'installation terminée, lancez **Docker Desktop** depuis le menu Démarrer.
5. Acceptez les conditions d'utilisation ("Docker Subscription Service Agreement" - c'est gratuit pour un usage personnel, éducatif ou petite entreprise).

### Étape 2.3 : Vérification

Ouvrez votre terminal (PowerShell, ou mieux, votre terminal WSL/Ubuntu) et tapez :

```bash
docker --version
```

---

## 3. Installation sur macOS (Intel & Apple Silicon)

Docker Desktop pour Mac fonctionne nativement sur les puces Intel et Apple Silicon (M1/M2/M3).

### Étape 3.1 : Téléchargement

1. Rendez-vous sur la page de téléchargement [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop/).
2. Choisissez la version correspondant à votre processeur :
   - **Mac with Apple chip** (M1/M2/M3)
   - **Mac with Intel chip**

### Étape 3.2 : Installation

1. Ouvrez le fichier `.dmg` téléchargé.
2. Glissez l'icône **Docker** dans le dossier **Applications**.
3. Lancez **Docker** depuis le dossier Applications ou via Spotlight.
4. Au premier lancement, Docker demandera des permissions privilégiées pour installer ses composants réseau. Entrez votre mot de passe macOS ou utilisez TouchID.

### Étape 3.3 : Vérification

Ouvrez le **Terminal** et tapez :

```bash
docker --version
```

Vous devriez voir une réponse du type `Docker version 25.x.x, build ...`.

---

## 4. Installation sur Linux (Ubuntu/Debian)

Sur Linux, nous n'utilisons généralement pas Docker Desktop (bien qu'il existe), mais le **Docker Engine** directement en ligne de commande pour plus de légèreté et de performance.

### Étape 4.1 : Nettoyage (si ancienne version)

```bash
sudo apt-get remove docker docker-engine docker.io containerd runc
```

### Étape 4.2 : Configuration du dépôt

```bash
# Mettre à jour l'index des paquets
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg

# Ajouter la clé GPG officielle de Docker
sudo mkdir -m 0755 -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# Configurer le dépôt
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
```

### Étape 4.3 : Installation du moteur

```bash
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

### Étape 4.4 : Vérification

```bash
sudo docker --version
```

---

## 5. Configuration Post-Installation

### 5.1 Linux : Gérer Docker sans 'sudo'

Par défaut, le démon Docker s'exécute en tant que `root`. Pour éviter de taper `sudo` devant chaque commande :

1. Créez le groupe `docker` (il existe souvent déjà) :
   ```bash
   sudo groupadd docker
   ```
2. Ajoutez votre utilisateur au groupe :
   ```bash
   sudo usermod -aG docker $USER
   ```
3. **Déconnectez-vous et reconnectez-vous** (ou tapez `newgrp docker`) pour que les changements prennent effet.
4. Testez : `docker ps` (sans sudo).

### 5.2 Windows & Mac : Ressources allouées

Docker Desktop tourne dans une machine virtuelle légère. Vous pouvez configurer les ressources qu'elle utilise.

1. Cliquez sur l'icône **Docker** dans la barre des tâches/menu bar.
2. Allez dans **Settings** (roue dentée) > **Resources**.
3. Ajustez :
   - **CPU** : Laissez par défaut ou augmentez si vous compilez beaucoup.
   - **Memory** : 2 Go est le minimum. 4 Go à 8 Go est recommandé pour des projets lourds.
   - **Swap** : 1 Go suffit généralement.
   - **Disk image size** : Augmentez si vous manquez de place pour vos images.

### 5.3 Activer Kubernetes (Optionnel)

Docker Desktop inclut un cluster Kubernetes local.
- Allez dans **Settings** > **Kubernetes**.
- Cochez **Enable Kubernetes**.
- Cliquez sur **Apply & Restart**.
*(Attention, cela consomme plus de ressources).*

---

## 6. Premier Lancement : Hello World

Maintenant que Docker est installé, lançons notre premier conteneur pour vérifier que tout fonctionne parfaitement, du client au démon jusqu'au registre.

### La commande magique

Ouvrez votre terminal et exécutez :

```bash
docker run hello-world
```

### Ce qui va se passer (Analyse du log)

Vous devriez voir une sortie ressemblant à ceci :

```text
Unable to find image 'hello-world:latest' locally
latest: Pulling from library/hello-world
c1ec31eb5944: Pull complete
Digest: sha256:d37b...
Status: Downloaded newer image for hello-world:latest

Hello from Docker!
This message shows that your installation appears to be working correctly.

To generate this message, Docker took the following steps:
 1. The Docker client contacted the Docker daemon.
 2. The Docker daemon pulled the "hello-world" image from the Docker Hub.
    (amd64)
 3. The Docker daemon created a new container from that image which runs the
    executable that produces the output you are currently reading.
 4. The Docker daemon streamed that output to the Docker client, which sent it
    to your terminal.
```

### Explication détaillée

1.  **`Unable to find image...`** : Docker a cherché l'image `hello-world` sur votre ordinateur et ne l'a pas trouvée.
2.  **`Pulling from library/hello-world`** : Docker a contacté le **Docker Hub** (le registre public par défaut) pour télécharger l'image.
3.  **`Hello from Docker!`** : Le conteneur a démarré, exécuté son petit programme d'affichage de texte, puis s'est arrêté.

---

## 7. Dépannage courant

- **Erreur "permission denied" (Linux)** : Vous avez oublié l'étape 5.1 ou n'avez pas redémarré votre session. Utilisez `sudo` en attendant ou refaites l'étape.
- **Erreur "error during connect" (Windows)** : Docker Desktop n'est probablement pas lancé. Vérifiez qu'il est bien démarré dans la barre des tâches.
- **WSL 2 installation is incomplete (Windows)** : Il manque peut-être la mise à jour du noyau Linux. Suivez le lien proposé dans la fenêtre d'erreur pour télécharger le patch MSI de Microsoft.
- **Virtualization not enabled** : Vous devez aller dans le BIOS de votre ordinateur (touche F2, F12, ou Del au démarrage) et activer "Intel VT-x" ou "AMD-V".

---
> 🚀 **Bravo !** Votre environnement Docker est prêt.
>
> Pour bien comprendre les bases avant de plonger dans le cours complet, passez à l'étape suivante :
> 👉 **[Document 0-bis — Projet Initiation : Maîtriser les Images Docker](./01_projet_initiation_images.md)**
