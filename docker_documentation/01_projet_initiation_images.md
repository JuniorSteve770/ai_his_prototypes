# 🐳 Document 0-bis — Projet Initiation : Maîtriser les Images Docker

> **Objectif** : Comprendre ce qu'est réellement une image Docker, comment elle se construit couche par couche, et comment la manipuler (construire, taguer, modifier).
>
> **Pré-requis** : Avoir Docker installé (voir [Document 0](./00_Installation_Configuration.md)).

---

## 1. Introduction : Qu'est-ce qu'une image ?

Une image Docker n'est pas un simple fichier ISO ou ZIP. C'est une **superposition de couches (layers)** en lecture seule.

Imaginez des calques transparents empilés les uns sur les autres :
1.  **Couche 1 (Base)** : Le système d'exploitation minimal (ex: Alpine Linux).
2.  **Couche 2** : Installation de Python.
3.  **Couche 3** : Copie de votre code source.

Quand vous lancez un conteneur, Docker ajoute une **couche inscriptible (writable layer)** tout en haut. Toutes les modifications que vous faites dans le conteneur (création de fichiers, logs, etc.) sont écrites dans cette couche fine. L'image en dessous reste INTACTE.

C'est pour cela que les conteneurs sont si légers : ils partagent tous les mêmes couches en lecture seule !

---

## 2. Le Projet : Site Web de la NASA (Simulation) 🚀

Nous allons jouer le rôle d'un ingénieur qui doit déployer une page web ultra-simple. Nous allons le faire de deux manières pour bien comprendre la différence.

### Étape 1 : Récupérer l'image de base

Nous allons utiliser **Nginx**, un serveur web très populaire. Pour l'instant, nous prenons l'image officielle.

Ouvrez votre terminal :

```bash
# 1. Récupérer l'image (pull)
docker pull nginx:alpine

# 2. Vérifier qu'elle est bien là
docker images
```

> **Pourquoi `:alpine` ?**
> Alpine est une distribution Linux minuscule (environ 5 Mo). L'image `nginx:latest` fait >100 Mo, alors que `nginx:alpine` en fait <40 Mo. Pour la production, on préfère souvent Alpine pour la sécurité et la performance.

---

### Étape 2 : La méthode "Sale" (Interactive & Manuelle) ❌

C'est ce qu'on faisait avec les machines virtuelles, mais c'est une **mauvaise pratique** avec Docker. Faisons-le juste une fois pour comprendre pourquoi.

1.  **Lancer le conteneur**
    ```bash
    docker run -d --name site-moche -p 8081:80 nginx:alpine
    ```
    Allez sur [http://localhost:8081](http://localhost:8081). Vous voyez la page "Welcome to nginx!".

2.  **Entrer dans le conteneur**
    Nous allons modifier la page d'accueil "à chaud".
    ```bash
    docker exec -it site-moche sh
    ```
    *(Note: sur Alpine, on utilise `sh` et non `bash` car bash n'est pas installé par défaut)*

3.  **Modifier le fichier**
    Dans le conteneur :
    ```bash
    # On écrase l'index.html
    echo "<h1>Site Moche v1 - Fait a la main</h1>" > /usr/share/nginx/html/index.html
    
    # On vérifie
    cat /usr/share/nginx/html/index.html
    
    # On sort
    exit
    ```
    Rafraîchissez [http://localhost:8081](http://localhost:8081). Le site a changé !

4.  **Créer une image depuis ce conteneur (A NE PAS FAIRE EN PROD)**
    On va "figer" l'état actuel du conteneur dans une nouvelle image.
    ```bash
    docker commit site-moche mon-site:v1-manuel
    ```

5.  **Vérifier**
    ```bash
    docker images
    ```
    Vous verrez `mon-site` avec le tag `v1-manuel`.

> **Pourquoi c'est mal ?**
> - Personne ne sait ce que vous avez fait dans le conteneur (pas de trace, pas de recette).
> - Difficile à reproduire.
> - Difficile à maintenir.

---

### Étape 3 : La méthode "Propre" (Dockerfile) ✅

C'est la méthode standard : **L'Infrastructure as Code**. On écrit la recette, et Docker cuisine l'image.

1.  **Créer un dossier pour le projet**
    ```bash
    mkdir mon-site-nasa
    cd mon-site-nasa
    ```

2.  **Créer le fichier `index.html`**
    ```html
    <!-- index.html -->
    <!DOCTYPE html>
    <html>
    <body style="background-color:black; color:white; text-align:center;">
        <h1>🚀 NASA Secret Project 🚀</h1>
        <p>Ce site a été déployé proprement avec Docker.</p>
    </body>
    </html>
    ```

3.  **Créer le `Dockerfile`** (sans extension !)
    ```dockerfile
    # 1. Image de base
    FROM nginx:alpine

    # 2. Métadonnées (optionnel mais recommandé)
    LABEL maintainer="Moi <moi@nasa.gov>"

    # 3. Copier notre site dans le dossier par défaut de Nginx
    COPY index.html /usr/share/nginx/html/index.html

    # 4. (Optionnel) Documenter le port
    EXPOSE 80
    ```

4.  **Construire l'image (Build)**
    ```bash
    # Le point . à la fin signifie "le dossier courant"
    docker build -t mon-site:v2-propre .
    ```

5.  **Lancer le conteneur propre**
    ```bash
    docker run -d --name site-nasa -p 8082:80 mon-site:v2-propre
    ```
    Allez sur [http://localhost:8082](http://localhost:8082). Le fond est noir, c'est notre site NASA !

---

### Étape 4 : Gestion des versions et Tags 🏷️

Une image est identifiée par son **hash** (ID unique). Les "tags" (comme `v1`, `latest`) ne sont que des étiquettes (des alias) qu'on colle sur cet ID.

1.  **Voir les IDs**
    ```bash
    docker images
    ```

2.  **Taguer pour la production**
    Imaginons que la v2 est parfaite. On veut lui donner le tag `latest` (la version par défaut).
    ```bash
    docker tag mon-site:v2-propre mon-site:latest
    ```

3.  **Vérifier**
    ```bash
    docker images
    ```
    Vous verrez que `mon-site:v2-propre` et `mon-site:latest` ont **exactement le même IMAGE ID**. Ce n'est pas une copie, c'est juste une autre étiquette !

---

### Étape 5 : Inspection et Histoire 🔍

Regardons comment notre image est faite.

1.  **Voir l'historique des couches**
    ```bash
    docker history mon-site:latest
    ```
    Vous verrez les couches :
    - La couche `COPY index.html ...` (votre ajout)
    - Les couches de Nginx
    - Les couches d'Alpine

2.  **Inspecter les détails techniques**
    ```bash
    docker inspect mon-site:latest
    ```
    C'est un JSON énorme. Cherchez `"Layers"`. Ce sont les chemins vers les fichiers physiques sur votre disque dur.

---

### Étape 6 : Nettoyage et Conclusion 🧹

1.  **Arrêter et supprimer les conteneurs**
    ```bash
    docker rm -f site-moche site-nasa
    ```

2.  **Supprimer les images de test**
    ```bash
    docker rmi mon-site:v1-manuel
    ```
    *(Note: Docker vous empêchera peut-être de supprimer si un conteneur arrêté l'utilise encore. C'est une sécurité !)*

### Ce que nous avons appris 🎓

| Concept | Explication |
| :--- | :--- |
| **Image** | Modèle en lecture seule, composé de couches. |
| **Conteneur** | Instance vivante d'une image (Image + Couche écriture). |
| **Pull** | Télécharger une image depuis un registre (Docker Hub). |
| **Commit** | Créer une image depuis un conteneur (mauvaise pratique). |
| **Build** | Créer une image depuis un Dockerfile (bonne pratique). |
| **Tag** | Alias donné à une image spécifique (ex: `v1`, `latest`). |

---
> 🔜 **Prochaine étape** : Maintenant que vous savez construire des images, apprenez à les manipuler (lancer, arrêter, isoler) avec le **[Document 0-ter — Cas Pratique 2 : Manipulation Basique](./02_exercices_basiques_conteneurs.md)**.
