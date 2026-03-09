# 📊 Monitoring & Logging
> **Module de Référence** : `src/monitoring_logging`

## 1. Vue d'Ensemble

Dans un système de trading autonome, "l'observabilité" est vitale. On doit savoir en temps réel si le système respire, s'il est en retard, ou s'il rencontre des erreurs.
Ce module centralise les logs et métriques.

---

## 2. Logging Structuré (JSON)

Fini les fichiers textes illisibles. Tous les modules émettent des logs au format JSON structuré.

**Format Standard** :
```json
{
  "timestamp": "2023-10-27T10:00:05Z",
  "level": "INFO",
  "service": "orchestrator",
  "module": "decision_maker",
  "message": "Order generated",
  "context": {
    "asset": "EURUSD",
    "score": 85,
    "strategy_version": "v1.2"
  }
}
```

Cela permet d'ingérer facilements les logs dans des outils comme ELK (Elasticsearch), Grafana Loki ou Datadog pour faire des recherches complexes.

---

## 3. Métriques de Performance (KPIs)

Le système expose des métriques clés pour la surveillance technique.

*   **System Latency** : Temps entre "Réception Tick" et "Envoi Ordre". Si > 500ms -> Alerte.
*   **Error Rate** : Nombre d'erreurs par minute.
*   **Data Freshness** : Âge de la dernière donnée reçue par actif.

---

## 4. Alerting (Telegram / Discord / Slack)

En cas de problème critique, on ne regarde pas les logs, on veut une notification sur le téléphone.

**Niveaux d'Alerte** :
1.  **INFO** (Silencieux) : "Trade exécuté : Buy EURUSD".
2.  **WARNING** (Notif discrète) : "Slippage élevé détecté sur dernier trade".
3.  **CRITICAL** (Réveil nuit) : "Perte de connexion Broker > 1min" ou "Crash Risk Engine".

Le module `alert_manager.py` permet de router ces messages vers un Bot Telegram ou un Webhook Discord configuré dans `configs/system.yaml`.
