# Agent Harness — Présentation Exécutive & Différenciation Marché

| Élément | Détail |
| :--- | :--- |
| **Positionnement** | Control Plane Zero Trust pour agents IA en environnement réglementé (assurance, app, BI, architecture) |
| **Principe central** | Séparation stricte entre Control Plane (autorité déterministe) et Data Plane (exécution IA non-autorité) |
| **Cible** | DSI, RSSI, Direction Architecture, Responsables app & BI |

---

## 1. La Problématique

Dans une compagnie d'assurance, l'adoption d'agents IA se heurte rarement à la capacité du modèle à rédiger du code ou du SQL — elle échoue sur la gouvernance d'exécution :

* **Absence de frontière d'autorité** : un agent qui lit, propose et publie dans le même contexte crée du shadow IT et expose des périmètres sensibles (données clients/santé, calculs actuariels).
* **Vulnérabilité TOCTOU en revue** : un correctif ou une spécification validée humainement peut changer avant publication si l'approbation n'est pas liée cryptographiquement au digest SHA-256.
* **Contournement de la séparation des tâches (SoD)** : auto-approbation, confusion des rôles Entra ID ou push direct sur main.
* **Preuves d'audit fragmentées** : logs dispersés sans chaînage WORM ni corrélation OpenTelemetry / SIEM pour répondre aux exigences SOX ou RSSI.
* **Dérapage FinOps & souveraineté** : escalade cloud incontrôlée ou fuite de données avant masquage.

---

## 2. Comment Agent Harness Résout le Problème

### Verrouillage côté serveur (PEP / PDP / PAP)
* Dérivation de `tenant_id`, `team` et `role` depuis l'identité (OIDC / Entra ID), refus par défaut (DENY), contrôle strict de la SoD (`approver_id != requester_id`).

### Intégrité CAS (SHA-256) de bout en bout
* Chaque livrable (`func_sha256`, `arch_sha256`, `code_sha256`, `uat_report_sha256`) est figé avant approbation ; toute altération déclenche un blocage (409 STALE_DIGEST).

### Orchestration bornée & chaînée
* Patrons pipeline (lecture seule app/BI), producer_reviewer (mutation avec modèle/revue distincte) et WorkflowSpec multi-portes (func → arch → dev → UAT), avec publication limitée aux branches `agent/*`.
* Zero push direct sur `main`.

### Preuve immuable & télémétrie
* Journal WORM hash-chaîné (`prev_hash` / `entry_hash`), réconciliation `worm_seq` ↔ SIEM et corrélation OpenTelemetry.

### FinOps & adaptabilité à l'existant
* Routage hybride (Ollama local → repli Azure OpenAI sous garde PDP), ou mode Split-Plane si le client n'a que GitHub Copilot (génération IDE, gouvernance/CI/SoD/SHA-256/WORM côté Control Plane).

---

## 3. Les Avantages Concrets

| Public | Avantage clé | Effet mesurable |
|---|---|---|
| **RSSI & Conformité** | Autorité hors-LLM, anti-TOCTOU, WORM + SIEM | Preuve d'audit reconstructible, 0 contournement SoD |
| **DSI & FinOps** | Quotas par tenant/équipe, coupure/repli déterministes | Prévisibilité budgétaire, souveraineté des données |
| **Architectes** | Chaînage ADR / OpenAPI / SQL + revue AgentSpec | Moins de dérive entre règles métier, code et BI |
| **Équipes app & BI** | Isolation par `run_id` (`agent/<slice>-<run_id>`), read-only SQL | Concurrence sans écrasement, adoption sans friction |

---

## 4. Différenciation Face aux Produits du Marché

| Dimension | Assistants IDE / Agents natifs (ex. Copilot, agents repo) | Frameworks d'orchestration (ex. LangGraph, SDKs) | Plateformes No-Code / Copilot Studio | Agent Harness |
|---|---|---|---|---|
| **Autorité de sécurité** | Liée à l'hôte / siège | À coder par chaque équipe | Dépendante de l'éditeur | Control Plane dédié (PEP/PDP hors-LLM) |
| **Anti-TOCTOU CAS (SHA-256)** | Rarement natif sur le cycle HITL | Absent par défaut | Limité | Natifs sur artefacts & transitions |
| **SoD serveur + multi-tenant** | Centré utilisateur/repo | Manuel | Centré tenant SaaS | Strict (approver != requester, Entra ID) |
| **Audit WORM + réconciliation SIEM** | Logs produit / export | À construire | Variable | Hash-chaîné + contrôle de séquence |
| **FinOps & routage souverain** | Forfait / catalogue éditeur | À intégrer | Quotas plateforme | Hard-stop par tenant + Ollama / Azure |
| **Compatibilité existant** | Moteur de proposition | Moteur de graphe | Écosystème fermé | Compatible Split-Plane (dont Copilot-only) |

**Ce qui fait la différence en comité :**
* Pas un énième wrapper LLM : le framework d'orchestration reste interchangeable (LangGraph aujourd'hui, adaptateur Microsoft Agent Framework demain) sans déplacer la gouvernance.
* Défense en profondeur sur les mutations : même avec un modèle ou un outil externe (comme GitHub Copilot en Split-Plane), la porte finale reste cryptographique et humaine.
* Coût de contrôle maîtrisé : seuls les livrables et transitions critiques déclenchent des portes HITL et des écritures d'audit complètes.

---

## 5. Trajectoire de Déploiement (Go / No-Go)

| Phase | Objectif | Livrables clés |
|---|---|---|
| **V0 (POC — 4 sem.)** | Prouver la gouvernance de bout en bout | `agent-doc-qa` + `agent-dev-patch`, SoD, SHA-256, WORM local, test de refus (403/409) |
| **V1 (Pilote — 6–8 sem.)** | Durcir pour la production assurance | Entra ID, mTLS/SPIFFE, Object Lock WORM, réconciliation SIEM, périmètre app + BI |
| **V2 (Échelle)** | Généraliser le catalogue (10–14 AgentSpec) | Chaîne `func` → `arch` → dev → UAT, migrations Strangler Fig Python/PHP → Rust/React |