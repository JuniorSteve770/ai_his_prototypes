# 📦 Document 0-ter — Cas Pratique 2 : Manipulation Basique des Conteneurs

> **Objectif** : Maîtriser le b.a.-ba de Docker : lancer, arrêter, supprimer des conteneurs et comprendre l'isolation.
>
> **Pré-requis** : Avoir fait le [Document 0-bis](./01_projet_initiation_images.md).

---

## 1. Rappel Fondamental : Image vs Conteneur

Avant de taper des commandes, gravons ceci dans le marbre :

| Concept | Analogie |
| :--- | :--- |
| **Image** 🖼️ | Un **moule** à gâteaux. Inerte, en lecture seule. |
| **Conteneur** 🧁 | Le **gâteau** sorti du moule. Vivant, modifiable, jetable. |

> **On ne lance pas une image, on lance un conteneur BASÉ sur une image.**
> On peut faire 1000 gâteaux (conteneurs) avec 1 seul moule (image).

---

## 2. Exercice 1 : Le Cycle de Vie (Naître, Vivre, Mourir) 🌱💀

Manipulons un conteneur Nginx simple.

### 2.1 Lancer (Run)
```bash
# -d : Détaché (en arrière-plan)
# --name : Donner un petit nom (sinon Docker invente "nervous_roentgen")
# -p : Port (Hôte:Conteneur)
docker run -d --name mon-serveur -p 8080:80 nginx:alpine
```
Vérifiez sur [http://localhost:8080](http://localhost:8080).

### 2.2 Arrêter (Stop)
Le conteneur existe toujours, mais il "dort" (ne consomme plus de CPU/RAM, mais prend de la place disque).
```bash
docker stop mon-serveur
```
Essayez [http://localhost:8080](http://localhost:8080) -> Ça ne marche plus.

### 2.3 Redémarrer (Start)
```bash
docker start mon-serveur
```
Le site est revenu !

### 2.4 Supprimer (Rm)
Pour supprimer, il faut d'abord l'arrêter (ou forcer).
```bash
docker stop mon-serveur
docker rm mon-serveur

# Astuce de pro : Forcer la suppression directement
# docker rm -f mon-serveur
```

---

## 3. Exercice 2 : La Preuve par l'Isolation 🛡️

C'est l'exercice le plus important pour comprendre Docker. Nous allons lancer **deux** conteneurs à partir de la **même** image.

### 3.1 Lancer les jumeaux
```bash
# Conteneur A sur le port 8081
docker run -d --name jumeau-1 -p 8081:80 nginx:alpine

# Conteneur B sur le port 8082
docker run -d --name jumeau-2 -p 8082:80 nginx:alpine
```

### 3.2 Modifier le Jumeau 1
Entrons dans le premier et cassons tout.
```bash
docker exec -it jumeau-1 sh

# Dans le conteneur jumeau-1 :
echo "Je suis le Jumeau 1 et j'ai été PIRATÉ !" > /usr/share/nginx/html/index.html
exit
```

### 3.3 Vérifier
- Allez sur [http://localhost:8081](http://localhost:8081) : **"Je suis le Jumeau 1..."** (Modifié)
- Allez sur [http://localhost:8082](http://localhost:8082) : **"Welcome to nginx!"** (Intact !)

> **Conclusion** : Ce qui se passe dans un conteneur RESTE dans le conteneur. Ils partagent la même image de base (lecture seule), mais ont chacun leur propre couche d'écriture.

---

## 4. Exercice 3 : Ports et Conflits navals ⚓

Chaque conteneur a son propre réseau interne. Ils peuvent tous écouter sur le port 80 **à l'intérieur**. C'est au moment de **publier** sur votre machine (l'hôte) que ça se corse.

### 4.1 Le conflit
Essayons de lancer un 3ème conteneur sur le port 8081 (déjà pris par Jumeau 1).
```bash
docker run -d --name jumeau-3 -p 8081:80 nginx:alpine
```
> 💥 **Erreur** : `Bind for 0.0.0.0:8081 failed: port is already allocated`.

### 4.2 La solution
Il suffit de changer le port **côté hôte** (le premier chiffre).
```bash
docker run -d --name jumeau-3 -p 8083:80 nginx:alpine
```
Ça marche ! Le conteneur écoute toujours sur le 80 (interne), mais vous y accédez via le 8083.

---

## 5. Exercice 4 : Logs et Débogage 🕵️‍♂️

Quand un conteneur tourne en arrière-plan (`-d`), on ne voit pas ce qu'il dit.

### 5.1 Voir les logs
Rafraîchissez plusieurs fois vos pages [localhost:8081](http://localhost:8081) et [localhost:8082](http://localhost:8082).
Puis regardez les logs :

```bash
docker logs jumeau-1
```
Vous verrez les requêtes HTTP (GET / ...) avec votre adresse IP.

### 5.2 Suivre en direct (Follow)
```bash
# -f pour "follow"
docker logs -f jumeau-1
```
Ouvrez votre navigateur et rafraîchissez. Les lignes apparaissent en temps réel !
*(Faites `Ctrl + C` pour quitter les logs)*

---

## 6. Grand Nettoyage (Prune) 🧹

Vous avez des conteneurs qui traînent (`jumeau-1`, `jumeau-2`, `jumeau-3`). Faisons le ménage.

### 6.1 Méthode chirurgicale
```bash
docker rm -f jumeau-1 jumeau-2 jumeau-3
```

### 6.2 Méthode bulldozer (À utiliser avec prudence !)
Supprime **tous** les conteneurs arrêtés.
```bash
docker container prune
```

---
> 🎓 **Bilan** : Vous savez maintenant jongler avec les conteneurs.
> - `run -d` pour lancer
> - `exec -it` pour entrer dedans
> - `logs` pour voir ce qui se passe
> - `rm -f` pour détruire
>
> Prêt pour la suite ? Retour au **[Document 1 — Cours Complet](./01_cours_docker_compose.md)** ou au **[Projet 1 : FastAPI](./03_projet1_fastapi_postgres.md)** !
