# 🤖 Policy Agent AI
> **Module de Référence** : `src/policy_agent_ai`

## 1. Vue d'Ensemble

Le Policy Agent est la couche d'intelligence sémantique du système. Contrairement aux agents techniques qui manipulent des chiffres, le Policy Agent manipule des *concepts* et du *texte* via un grand modèle de langage (LLM). Il agit comme un officier de conformité et un narrateur.

### 🛑 Responsabilités
*   **CE QU'IL FAIT** :
    *   **Gouvernance** : Valide la "cohérence narrative" d'un trade (Check de sanity).
    *   **Explicabilité** : Rédige une explication humaine du *pourquoi* le trade est pris.
    *   **Sentiment Analysis** : (Optionnel) Analyse les news économiques si fournies en contexte.
*   **CE QU'IL NE FAIT PAS** :
    *   Il ne calcule pas de moyenne mobile.
    *   Il ne remplace pas le Risk Engine (qui est mathématique et strict). L'IA peut se tromper, le Risk Engine non.

---

## 2. Workflow d'Interaction

L'Orchestrateur sollicite le Policy Agent uniquement quand un trade est pré-validé techniquement.

**Input Prompt (Généré par le système)** :
```text
Role: Senior Risk Manager
Context:
- Asset: EURUSD
- Signal: STRONG BUY (Score 85/100)
- Technicals: H4 Bullish Trend, H1 Momentum Positive
- Risk: Volatility Low (ATR < Avg), but Key Resistance at 1.0600 nearby.
Task:
Review this trade setup. Check for contradictions between Trend and Resistance.
Output: JSON with "approval" (BOOL) and "reasoning" (String).
```

**Output LLM** :
```json
{
  "approval": true,
  "reasoning": "Trade approuvé. La tendance H4 est robuste. Bien que la résistance 1.0600 soit proche, le momentum H1 suggère une probabilité de cassure (Breakout). Stop Loss bien protégé sous le creux récent."
}
```

---

## 3. Configuration & Modèles

Le module est conçu pour être agnostique du modèle (Model Agnostic).

*   **Fournisseurs supportés** :
    *   OpenAI API (GPT-4o / GPT-3.5-turbo).
    *   Anthropic API (Claude 3.5 Sonnet) -> Recommandé pour l'analyse complexe.
    *   Local LLM (Ollama / Llama 3) -> Pour la confidentialité totale et zéro coût API.

La configuration se fait dans `configs/ai_config.yaml` (sélection du modèle, température, max_tokens).

---

## 4. Coût & Latence

L'appel à un LLM introduit une latence (1 à 3 secondes).
*   **Optimisation** : Le Policy Agent n'est appelé *que* pour les Timeframes > M15. Pour le Scalping (M1), on désactive l'IA pour privilégier la vitesse.
*   **Failover** : Si l'API LLM ne répond pas en < 5s, le système *Bypass* l'IA (ou rejette le trade selon le niveau de sécurité choisi `strict_mode`).
