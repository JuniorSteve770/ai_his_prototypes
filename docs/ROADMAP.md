# Roadmap: Système de Trading Multi-Agents
> **Document de Référence et de Suivi de Projet**

Ce document sert de feuille de route pour le développement, le déploiement et la maintenance du système de trading algorithmique.

---

## 📅 Phase 1 : Fondations & Infrastructure (Semaines 1-2)
**Objectif** : Avoir un environnement Docker fonctionnel et un "Feature Store" capable de recevoir des données.

- [ ] **1.1 Initialisation du Projet**
    - [ ] Création du dépôt Git et de la structure de dossiers (`/src`, `/docker`, `/configs`).
    - [ ] Configuration de `docker-compose.yml` (Services squelettes : DB, Feature Engine, Orchestrator).
- [ ] **1.2 Persistance des Données (Le Bus)**
    - [ ] Lancement du conteneur PostgreSQL/TimescaleDB.
    - [ ] Définition du schéma SQL pour la table `market_features` (voir Spécifications Techniques).
    - [ ] Script de test de connexion et d'écriture/lecture.
- [ ] **1.3 Pipeline d'Ingestion (Raw Data)**
    - [ ] Création du connecteur MT5/Broker (Python).
    - [ ] Script d'ingestion des bougies historiques (Backfill) vers la DB.

## 🧠 Phase 2 : Les Sens (Feature Agents) (Semaines 3-4)
**Objectif** : Transformer les données brutes en signaux techniques normalisés.

- [ ] **2.1 Moteur de Calcul (Feature Engine)**
    - [ ] Implémentation de la classe de base `Agent` (Inputs/Outputs standardisés).
    - [ ] Intégration des librairies de calcul (`pandas-ta` ou `ta-lib`).
- [ ] **2.2 Développement des Agents Spécifiques**
    - [ ] **Candle Agent** : Détection de patterns (Marteau, Avalante) et contexte (Haussier/Baissier).
    - [ ] **SMA Agent** : Calculs multi-timeframes, pentes, et croisements.
    - [ ] **MACD Agent** : Histogramme, lignes de signal et divergences.
    - [ ] **Stoch Agent** : Zones de surachat/survente.
- [ ] **2.3 Validation des Données**
    - [ ] Comparaison des sorties avec des calculs Excel ou TradingView pour validation.

## 🎯 Phase 3 : Le Cerveau (Orchestrateur) (Semaines 5-6)
**Objectif** : Prendre des décisions basées sur les signaux agrégés.

- [ ] **3.1 Logique de Scoring**
    - [ ] Implémentation du système de pondération (Ex: H4 a plus de poids que M15).
    - [ ] Création de la matrice de décision (Si Score > 70 alors Signal d'Achat).
- [ ] **3.2 Filtre de Risque (Risk Engine - V1)**
    - [ ] Vérification basique de la volatilité et du spread.
    - [ ] Calcul de la taille de position (Risk Management basique).
- [ ] **3.3 Exécution (Paper Trading)**
    - [ ] Connexion du "Signal" à l'API d'exécution en mode démo.
    - [ ] Logging des ordres envoyés vs ordres exécutés.

## 🤖 Phase 4 : Intelligence & Gouvernance (Semaines 7-8)
**Objectif** : Ajouter une couche de validation par IA et des rapports avancés.

- [ ] **4.1 Policy Agent (IA)**
    - [ ] Intégration d'un LLM (local ou API) pour analyser les snapshots de décision.
    - [ ] Prompt Engineering pour la validation ("Est-ce que ce trade contredit la tendance de fond ?").
- [ ] **4.2 Reporting & Dashboarding**
    - [ ] Script d'export quotidien DB vers Excel (Format lisible pour humain).
    - [ ] Dashboard de suivi de performance (Winrate, Drawdown).

## 🚀 Phase 5 : Optimisation & Live (Semaine 9+)
**Objectif** : Robustesse et passage en production.

- [ ] **5.1 Hardening Docker**
    - [ ] Gestion des redémarrages automatiques (Restart policies).
    - [ ] Monitoring des conteneurs (Logs centralisés).
- [ ] **5.2 Backtesting Engine (Market Memory)**
    *   [ ] Développement du Replay Engine (Walk-forward).
    *   [ ] Construction de la base de connaissance (Pattern Mining).
    *   [ ] Intégration de la boucle de validation dans l'Orchestrateur.
- [ ] **5.3 Go Live**
    - [ ] Déploiement sur serveur (VPS).
    - [ ] Activation du trading réel avec petits montants.
