# MLflow Project – Guide d’exécution Local vs EC2

Ce document décrit **la manière correcte et reproductible d’exécuter ce projet MLflow** :

* en **local sous Windows** (phase de développement / debug)
* sur **EC2 sous Linux** (phase d’entraînement distant / production)

L’objectif est d’éviter toute divergence d’environnement et les erreurs classiques liées à MLflow Projects.

---

## 1. Pré-requis généraux

* MLflow installé (`pip install mlflow`)
* Python installé
* Accès au backend MLflow (local ou distant)
* Accès AWS si stockage distant (S3)

---

## 2. Exécution en local (Windows)

### 2.1 Contraintes importantes

* **Windows n’est pas compatible avec `pyenv`**
* **MLflow Projects ne supporte pas Python 3.13 en gestion automatique d’environnement**
* Toute tentative de création de virtualenv par MLflow échouera

👉 **Il faut impérativement utiliser l’environnement Python actif**.

---

### 2.2 Commande officielle (OBLIGATOIRE)

Depuis le dossier contenant `MLProject` :

```powershell
mlflow run . -e local --env-manager=local
```

Cette commande :

* n’utilise **ni Docker**
* n’utilise **ni Conda**
* n’utilise **ni virtualenv**
* n’installe **aucune version de Python**

MLflow se limite à :

* créer un run
* exécuter `train.py`
* logger les métriques et artifacts

---

### 2.3 Configuration du tracking en local

Option simple (recommandée pour tests) :

```powershell
$env:MLFLOW_TRACKING_URI="file:///C:/Users/<user>/mlruns"
```

Les runs sont stockés localement dans le dossier `mlruns/`.

---

### 2.4 Vérifications utiles

```powershell
python --version
mlflow --version
echo $env:MLFLOW_TRACKING_URI
```

Versions recommandées :

* Python 3.9, 3.10 ou 3.11
* MLflow >= 2.x

---

## 3. Exécution sur EC2 (Linux)

### 3.1 Principe

Sur EC2, **Docker est la source de vérité de l’environnement**.

* Python est fourni par l’image Docker
* MLflow ne gère aucun environnement Python
* L’exécution est strictement reproductible

---

### 3.2 Commande officielle EC2

```bash
mlflow run . -e docker
```

Cette commande :

* tire l’image Docker définie dans `MLProject`
* monte le projet dans le conteneur
* injecte les variables d’environnement
* exécute exactement le même `train.py`

---

### 3.3 Variables d’environnement requises

Avant l’exécution sur EC2 :

```bash
export MLFLOW_TRACKING_URI=http://<mlflow-server>:5000
export AWS_ACCESS_KEY_ID=...
export AWS_SECRET_ACCESS_KEY=...
export BACKEND_STORE_URI=...
export ARTIFACT_ROOT=...
```

⚠️ Le serveur MLflow **doit être actif** (pas en sleeping).

---

## 4. Règles d’or (à ne pas violer)

❌ Ne jamais lancer en local :

```powershell
mlflow run .
```

❌ Ne pas utiliser `conda_env` ou `python_env` en local Windows

❌ Ne pas dépendre de chemins spécifiques Windows dans `train.py`

✅ Toujours utiliser `--env-manager=local` en local

✅ Toujours utiliser Docker sur EC2

---

## 5. Résumé rapide

| Environnement   | Entry point | Commande                                    | Gestion Python |
| --------------- | ----------- | ------------------------------------------- | -------------- |
| Local (Windows) | `local`     | `mlflow run . -e local --env-manager=local` | Python système |
| EC2 (Linux)     | `docker`    | `mlflow run . -e docker`                    | Docker         |

---

## 6. Support

Si une erreur survient :

1. Vérifier le tracking URI
2. Vérifier l’environnement actif
3. Vérifier l’entry point utilisé

Ce document doit être suivi **à la lettre** pour garantir la reproductibilité.
