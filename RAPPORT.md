# Rapport de TP – CI/CD M1

Nom(s) : Serunthi SUPPIAH @SerunthiS
Dépôt : https://github.com/SerunthiS/vincitasks

## Jour 1 – Contrôle des changements et premier pipeline
### Règles de protection choisies et justification :

Une protection a été configurée sur la branche principale main du dépôt GitHub.

Les règles mises en place comprennent :

- L'obligation de passer par une Pull Request avant de fusionner du code dans main.

- La validation des contrôles CI avant toute fusion.

- Une revue de code obligatoire par un reviewer autorisé.

- L'utilisation d'un fichier CODEOWNERS pour définir les responsables de la validation de certains fichiers.

CODEOWNERS :
```
* @SerunthiS @kisat0 @Etem-Source
/.github/workflows/ @SerunthiS @kisat0 @Etem-Source
```
Ces règles permettent de limiter les modifications non contrôlées et d'améliorer la qualité du code intégré dans la branche principale.

| Règle | Configuration  |
|---|---|
| **Require a pull request before merging** | Obligation de créer une Pull Request avant de fusionner dans `main`. |
| **Require approvals** | Une approbation par un reviewer autorisé est nécessaire avant la fusion. |
| **Require review from Code Owners** | Les modifications doivent être approuvées par un responsable défini dans `.github/CODEOWNERS`. |
| **Require status checks to pass** | Les contrôles CI doivent réussir avant la fusion. |


![alt text](captures/image.png)

![alt text](captures/image-1.png)

### Preuve du refus de push direct (capture) :
La protection de la branche main impose un passage par une Pull Request.

Capture: 
Nous recevons bien le message de refus d'un push direct sur main, si ce test a bien été effectué.
```
remote: error: GH013: Repository rule violations found for refs/heads/main

Changes must be made through a pull request.

! [remote rejected] main -> main
(push declined due to repository rule violations)
```
![alt text](captures/image-4.png)
Lors d'une tentative de git push vers la branche main, GitHub a rejeté l'opération avec l'erreur GH013. Le message « Changes must be made through a pull request » confirme que la règle de protection de la branche principale fonctionne correctement 

Les Pull Requests réalisées ont montré que la fusion pouvait être bloquée tant que la revue de code obligatoire n'était pas obtenue.

Par exemple, lors de l'ajout du workflow de rollback, GitHub a affiché le message "Review required" et a demandé l'approbation du Code Owner avant d'autoriser la fusion.


Pour l'étape 5 : j'ai fait :
```
git switch -c feat/priorite-taches
```
  - `app/db.py` : colonne `priority TEXT NOT NULL DEFAULT 'normale'` ;
  - `app/routes.py` : lecture du champ `priorite`, validation (`basse`, `normale`, `haute`,
code 400), ajout dans `_to_dict`.
- Ajout des deux tests : `test_priority_invalid()` et `test_priority_default()`
- Commit au format Conventional Commits : feat: ajout du champ priorite, test

### Règles de protection choisies et justification (étape 6)

| Règle de protection | Justification |
|---|---|
| **Target : main — Active** | Applique les règles de protection à la branche principale afin de sécuriser le code de référence du projet. |
| **Restrict deletions** | Empêche la suppression accidentelle ou malveillante de la branche `main`. |
| **Block force pushes** | Empêche la réécriture forcée de l'historique Git et préserve la traçabilité des modifications. |
| **Require a pull request before merging** | Oblige à passer par une Pull Request afin d'éviter l'intégration directe de code non vérifié. |
| **Require approvals : 1 approbation** | Impose une validation humaine avant la fusion pour réduire le risque d'introduire des erreurs. |
| **Dismiss stale pull request approvals when new commits are pushed** | Annule les approbations précédentes lorsqu'un nouveau commit est ajouté afin d'éviter de fusionner du code modifié après sa validation. |
| **Require review from Code Owners** | Impose la validation des responsables définis dans `CODEOWNERS` afin d'éviter des modifications non contrôlées. |
| **Require conversation resolution before merging** | Oblige à résoudre les discussions de revue avant la fusion pour éviter de laisser des problèmes signalés sans réponse. |
| **Bypass list : vide** | Empêche les utilisateurs de contourner les règles de protection et les validations obligatoires. |

## Premier pipeline CI
Un workflow .github/workflows/ci.yml a été créé pour automatiser les contrôles du projet.

Il comprend trois vérifications principales :

- Contrôle

- Objectif

- Ruff



- Vérifier la qualité et le style du code Python

- Tests Python 3.11

- Vérifier le fonctionnement de l'application sous - Python 3.11

- Tests Python 3.12

Vérifier le fonctionnement sous Python 3.12

Une matrice GitHub Actions permet de tester l'application avec plusieurs versions de Python.

Le cache des dépendances pip a été configuré afin de limiter les téléchargements répétitifs et d'accélérer les exécutions suivantes.

### Durée du pipeline avant / après cache :
![alt text](captures/image-2.png)
![alt text](captures/image-3.png)

### Difficultés rencontrées :
Plusieurs difficultés ont été rencontrées :

Gestion des branches Git : certaines modifications ont été enregistrées sur une branche différente de celle prévue. Il a fallu vérifier la branche courante, créer ou renommer une branche et pousser les commits vers le dépôt distant.

Authentification GitHub : des problèmes de permissions ont été rencontrés lors des manipulations Git, notamment en raison de l'utilisation de plusieurs comptes GitHub.

Protection de main : certaines Pull Requests étaient bloquées malgré la réussite de la CI, car une approbation par le Code Owner était obligatoire.

Ces difficultés ont permis de mieux comprendre le fonctionnement des branches, des Pull Requests et des règles de protection GitHub.

## Jour 2 – Build, versionnement et déploiement continu
### 1. Construction de l'image Docker

Un Dockerfile multi-stage a été créé pour conteneuriser l'application VinciTasks.

La première étape installe les dépendances Python dans /install. La seconde construit l'image finale à partir de python:3.12-slim, en récupérant uniquement les dépendances nécessaires et le code applicatif.

Les principales exigences respectées sont :

- Utilisation de Python 3.12 slim.

- Exécution avec un utilisateur non-root (UID 10001).

- Utilisation de Gunicorn sur le port 8000.

- Transmission de la version via APP_VERSION.

- Stockage de la base SQLite dans /tmp/vincitasks.db.

- Vérification de l'état de santé via /health.

- Exclusion des fichiers inutiles grâce à .dockerignore.

Cette configuration réduit la taille de l'image et limite certains risques liés à l'exécution de processus avec les privilèges root.

### Comparaison des images
![alt text](captures/image-5.png)

L'utilisation de l'image slim permet une réduction approximative de 88 % de la taille de l'image Docker.

Un workflow .github/workflows/cd.yml a été créé pour automatiser la construction et la publication des images Docker dans GitHub Container Registry.

Le job image utilise notamment :

docker/setup-buildx-action pour préparer la construction.

docker/login-action pour l'authentification à GHCR.

docker/metadata-action pour générer les tags.

docker/build-push-action pour construire et publier l'image.

Le workflow est déclenché lors d'un push sur main ou de la publication d'un tag correspondant au format v*.*.*.

L'image est publiée avec un tag de version et/ou un tag lié au commit Git.

Le digest SHA-256 est également récupéré afin de construire une référence immuable de l'image.

Intérêt du digest : contrairement à un tag qui peut être réattribué, le digest identifie précisément le contenu de l'image. Il garantit que les environnements utilisent la même image construite et validée.

Deux environnements GitHub ont été configurés :

Recette : le déploiement est automatisé après la construction de l'image.

Production : le déploiement nécessite une approbation préalable d'un reviewer autorisé.

Le pipeline suit l'ordre :

image -> deploy-recette -> deploy-production

Les scripts scripts/deploy.sh et scripts/smoke-test.sh permettent de démarrer le conteneur Docker et de vérifier le fonctionnement de l'application.

Le smoke test interroge /health et contrôle que la version retournée correspond à celle attendue.

Lors de l'exécution du pipeline après la fusion de la Pull Request #7, les trois jobs ont réussi.

Une demande d'approbation a été affichée avant le déploiement en production.

![alt text](captures/image-6.png)
![alt text](captures/image-7.png)
![alt text](captures/image-8.png)
![alt text](captures/image-9.png)
![alt text](captures/image-10.png)
![alt text](captures/image-11.png)
![alt text](captures/image-12.png)

Ce résumé contient :

La référence complète de l'image Docker et son digest.

La version de l'application.

Le commit Git associé.

Le compte GitHub ayant déclenché l'exécution.

### 5. Versionnement et release automatique
Un job release a été ajouté au workflow CD.

Il s'exécute uniquement lorsqu'un tag Git commençant par v déclenche le pipeline et que le déploiement en production a réussi.

Le projet utilise le principe du Semantic Versioning, fondé sur trois nombres : MAJOR.MINOR.PATCH.

#### Rollback
Le passage de v1.0.0 à v1.1.0 correspond à un incrément mineur, car le champ « priorité » représente une nouvelle fonctionnalité qui ne doit pas introduire de rupture de compatibilité.

Un workflow .github/workflows/rollback.yml a été créé afin de permettre un retour arrière manuel vers une version antérieure.

Il utilise workflow_dispatch, avec un paramètre obligatoire version.

Lorsqu'il est déclenché, le workflow :

- Demande l'approbation de l'environnement production.

- Se connecte à GHCR.

- Vérifie que l'image demandée existe.

- Déploie cette image.

- Exécute un smoke test.

- Génère un résumé de l'opération.

En cas d'image inexistante, le workflow s'arrête explicitement avant le déploiement.

![alt text](captures/image-14.png)

### Exercice d'incident : restauration de la version 1.0.0

Un rollback manuel a été déclenché depuis GitHub Actions.

### Temps de restauration mesuré

| Indicateur | Valeur |
|---|---|
| T0 — Heure de décision | 20:03:26 |
| Début du smoke test | 20:06:00 |
| T1 — Fin estimée du smoke test | 20:06:02 |
| Temps de restauration estimé | **2 min 36 s** |
| Résultat | Succès |

Après validation de l'environnement de production, le workflow a récupéré l'image ghcr.io/serunthis/vincitasks:1.0.0 et a lancé le conteneur.

Le smoke test a réussi après une première tentative de connexion ayant rencontré une erreur temporaire curl: (56) Recv failure: Connection reset by peer.

Le mécanisme de nouvelle tentative prévu dans le script a permis de poursuivre le test jusqu'à sa réussite.

Deux pistes d'amélioration : 

1. Automatiser davantage le rollback. Une sélection simplifiée des dernières versions stables et un déclenchement guidé permettraient de réduire le temps de manipulation et les risques d'erreur.

2. Précharger les images Docker et utiliser une stratégie blue-green. La conservation d'une version stable prête à être redémarrée permettrait de réduire le temps de téléchargement et de bascule.

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

### Comparaison Gitleaks et Bandit

Gitleaks et Bandit sont deux outils complémentaires permettant d'identifier des risques de sécurité dans le projet VinciTasks.

**Gitleaks** recherche principalement des secrets potentiellement exposés, notamment dans l'historique Git. Il a identifié une alerte `generic-api-key` dans le fichier `app/config.py`, à la ligne 10.

**Bandit** réalise une analyse statique du code Python afin de détecter des pratiques de programmation potentiellement dangereuses. La règle `B105` permet notamment d'identifier certaines chaînes de caractères codées en dur pouvant correspondre à des mots de passe.

Les résultats des deux outils peuvent se recouper, mais ils ne sont pas nécessairement identiques, car leurs méthodes de détection et leurs périmètres d'analyse sont différents.

### Étape 1 – Inventaire des secrets avec Gitleaks

| Fichier et ligne | Règle Gitleaks | Vrai secret ou faux positif ? | Justification |
|---|---|---|---|
| `app/config.py:10` | `generic-api-key` | Secret codé en dur (validité à confirmer) | La variable `STORAGE_SECRET_ACCESS_KEY` contient une valeur directement inscrite dans le code source. Elle ressemble à une clé d'accès au stockage. Il faut vérifier si elle est réellement utilisable ou s'il s'agit d'une valeur fictive du TP. |


## Bandit
| Fichier et ligne | Règle Bandit | Problème détecté | Sévérité |
|---|---|---|---|
| `app/config.py:8` | B105 | Clé secrète de l'application codée en dur | Faible |
| `app/config.py:10` | B105 | Clé secrète de stockage codée en dur | Faible |
| `wsgi.py:6` | B104 | Écoute sur toutes les interfaces réseau | Moyenne |
| `app/routes.py:80` | B608 | Risque d'injection SQL | Moyenne |
| `app/routes.py:88` | B506 | Chargement YAML non sécurisé | Moyenne |

**Bilan Bandit :**
- 114 lignes de code analysées.
- 5 alertes détectées.
- 2 alertes de sévérité faible.
- 3 alertes de sévérité moyenne.
- 0 alerte de sévérité élevée.

#### Comparaison Gitleaks et Bandit

Les deux outils ne détectent pas exactement les mêmes problèmes.

Gitleaks analyse les secrets potentiellement exposés dans l'historique Git.
Il a détecté une clé de stockage dans `app/config.py`, à la ligne 10.

Bandit analyse le code source Python pour identifier des pratiques de
programmation potentiellement dangereuses. Avec la règle B105, il a
détecté deux secrets codés en dur : `SECRET_KEY` et
`STORAGE_SECRET_ACCESS_KEY`.

Les deux outils ont donc détecté la variable `STORAGE_SECRET_ACCESS_KEY`,
mais Bandit a également identifié une autre clé codée en dur.

### Procédure de rémédiation

La première action à faire c'est de prévenir le responsable technique et le RSSI afin de déclencher la procédure de gestion d'incident.

L'équipe doit identifier/analyser les services utilisant les secrets opposés, puis révoquer (dans les 24h) / désactiver rapidement les identifiants compromis afin d'empêcher toute utilisation non autorisés.

2. Vérification d'un éventuel usage frauduleux

L'équipe de sécurité doit examiner les journaux d'activité des services concernés :

Historique des connexions et des authentifications.

Adresses IP et emplacements inhabituels.

Actions réalisées avec les identifiants compromis.

Accès, modifications ou suppressions de données.

Éventuelles créations de comptes ou de nouvelles clés d'accès.

L'analyse doit couvrir la période d'exposition des secrets, depuis leur introduction dans le dépôt jusqu'à leur révocation.

### Création de nouveaux secrets

Après la désactivation des identifiants compromis, l'équipe doit :

Générer de nouveaux secrets.

Leur attribuer uniquement les permissions nécessaires.

Les stocker dans un gestionnaire de secrets sécurisé.

Mettre à jour la configuration des applications et des services.

Vérifier le bon fonctionnement de l'application.

Les nouveaux secrets ne doivent jamais être ajoutés directement au code source.

Ensuite on corrige le code et supprimer les valeurs codées en dur et utiliser des variables d'environnement ou un gestionnaire de secrets.

4. Correction du code et contrôles

Les valeurs sensibles présentes dans app/config.py doivent être remplacées par une lecture depuis des variables d'environnement ou un gestionnaire de secrets.

L'équipe doit également vérifier que les secrets ne figurent pas dans les fichiers de configuration, les journaux ou les artefacts de déploiement.

Une nouvelle analyse Gitleaks et Bandit doit être réalisée. Des contrôles automatiques seront ajoutés au pipeline CI/CD afin de détecter les futures expositions.
Avantages :

Réduire l'exposition des secrets dans l'historique du dépôt.

Éviter qu'un utilisateur récupère facilement les anciennes valeurs.

Assainir l'historique du projet.

Risques :

Modification des identifiants des commits.

Nécessité de synchroniser ou de recréer les clones locaux.

Perturbation possible des branches, pull requests et références existantes.

Risque de perte de travail en cas de mauvaise manipulation.

Limites :

La réécriture de l'historique ne garantit pas la disparition des secrets des clones existants, des forks, des caches ou des copies déjà téléchargées.





# TP3C — Sécurisation du pipeline CI/CD VinciTasks

---

## Étape 7 — Mise en place du pipeline de sécurité

### 7.1. Objectif

Créer un workflow GitHub Actions permettant d'automatiser les analyses de sécurité du projet.

Le workflow est défini dans :

`.github/workflows/security.yml`

### 7.2. Organisation du workflow

Le pipeline contient cinq jobs de sécurité.

| Job | Outil | Fonction |
|---|---|---|
| `secrets` | Gitleaks | Détecter les secrets présents dans le dépôt. |
| `sast` | Semgrep | Rechercher des vulnérabilités dans le code et les configurations. |
| `bandit` | Bandit | Analyser la sécurité du code Python. |
| `sca` | pip-audit et Trivy | Vérifier les dépendances et les fichiers du projet. |
| `image` | Docker et Trivy | Analyser l'image Docker et générer un SBOM. |

Le workflow est configuré pour s'exécuter notamment lors des Pull Requests vers `main`, des pushs vers `main`, selon une planification hebdomadaire et manuellement.

### 7.3. Exécution du pipeline

Une Pull Request de sécurité a été ouverte :

**PR #24 — `security: finalisation des scans de securite`**

Les premières exécutions ont montré les résultats suivants :

| Contrôle | Résultat initial |
|---|---|
| Gitleaks | Réussi |
| Semgrep | Job réussi, avec cinq alertes remontées dans Code Scanning |
| Bandit | Échec |
| pip-audit / SCA | Échec |
| Scan image Docker / SBOM | Échec |

Les échecs ont permis d'identifier les vulnérabilités à traiter lors des étapes suivantes.

### 7.4. Analyse des résultats

Les contrôles ont mis en évidence trois catégories de risques :

1. Des vulnérabilités dans le code Python.
2. Des dépendances Python présentant des vulnérabilités connues.
3. Des vulnérabilités dans les composants de l'image Docker.

Les alertes Semgrep concernaient notamment l'utilisation de références d'actions GitHub modifiables, qui devraient être épinglées à des références immuables.

---

## Étape 8 — Analyse des vulnérabilités détectées

### 8.1. Analyse Bandit

La commande utilisée est :

```bash
bandit -r app wsgi.py --severity-level medium
```

Trois problèmes ont été identifiés.

| Identifiant | Fichier | Problème | Risque |
|---|---|---|---|
| B608 | `app/routes.py` | Construction d'une requête SQL par concaténation | Injection SQL |
| B506 | `app/routes.py` | Chargement YAML non sécurisé | Exécution de code ou création d'objets dangereux |
| B104 | `wsgi.py` | Écoute sur `0.0.0.0` | Exposition du serveur de développement |

Le fichier `wsgi.py` activait également le mode debug de Flask, ce qui constituait un risque supplémentaire.

### 8.2. Analyse des dépendances avec pip-audit

Commande exécutée :

```bash
pip-audit -r requirements.txt
```

**Résultat initial :**

```text
Found 25 known vulnerabilities in 4 packages
```

Les dépendances concernées étaient :

| Package | Version vulnérable | Version corrective retenue |
|---|---|---|
| Flask | 3.0.3 | 3.1.3 |
| Werkzeug | 3.0.3 | 3.1.9 |
| Jinja2 | 3.1.4 | 3.1.6 |
| Requests | 2.31.0 | 2.33.0 |

Le rapport affichait 25 signalements, comprenant plusieurs répétitions d'identifiants de vulnérabilités.

### 8.3. Analyse de l'image Docker avec Trivy

L'analyse initiale de l'image Docker a signalé :

- **210 vulnérabilités HIGH**.
- **2 vulnérabilités CRITICAL**.
- **212 vulnérabilités HIGH/CRITICAL au total**.

Ces vulnérabilités concernaient notamment des bibliothèques et composants système présents dans l'image.

La correction des dépendances Python ne suffit pas à supprimer automatiquement ces vulnérabilités système.

### 8.4. Priorisation

Les corrections ont été organisées selon les risques :

- Corriger les vulnérabilités exploitables dans le code applicatif.
- Mettre à jour les dépendances Python vulnérables.
- Réexaminer l'image Docker et ses composants système.
- Traiter les alertes restantes du pipeline.

---

## Étape 9 — Correction des vulnérabilités avec TDD

- **RED :** écrire les tests et constater leur échec sur le code vulnérable.
- **GREEN :** corriger le code et vérifier que les tests réussissent.

Les tests ont été ajoutés dans :

`tests/test_security.py`

![alt text](captures/image-17.png)
![alt text](captures/image-18.png)
![alt text](captures/image-19.png)
![alt text](captures/image-20.png)
### 9.2. Phase RED — Avant correction

Trois tests de non-régression ont été créés.

| Test | Comportement attendu | Résultat avant correction |
|---|---|---|
| `test_recherche_injection_sql` | Une injection SQL ne doit retourner aucune tâche | Échec : une tâche était retournée |
| `test_import_yaml_dangereux` | Un document YAML dangereux doit être refusé avec HTTP 400 | Échec : HTTP 201 et exécution de la commande de démonstration |
| `test_serveur_developpement_securise` | Debug désactivé et écoute limitée à l'interface locale | Échec : `debug=True` |

Commande :

```bash
pytest -v tests/test_security.py
```

**Résultat :**

```text
3 failed in 0.24s
```

### 9.3. Correction B608 — Injection SQL

**Ancien code :**

```python
query = "SELECT * FROM tasks WHERE title LIKE '%" + q + "%'"
rows = get_db().execute(query).fetchall()
```

La valeur fournie par l'utilisateur était directement concaténée dans la requête SQL.

**Nouveau code :**

```python
query = "SELECT * FROM tasks WHERE title LIKE ?"
rows = get_db().execute(query, (f"%{q}%",)).fetchall()
```

L'utilisation d'une requête paramétrée empêche que la saisie utilisateur soit interprétée comme une partie de la syntaxe SQL.

### 9.4. Correction B506 — Import YAML dangereux

**Ancien code :**

```python
data = yaml.load(request.get_data(as_text=True), Loader=yaml.Loader)
```

**Nouveau code :**

```python
try:
    data = yaml.safe_load(request.get_data(as_text=True))
except yaml.YAMLError:
    return {"error": "Document YAML invalide"}, 400
```

La fonction `safe_load()` empêche le chargement des objets Python dangereux pris en charge par le chargeur non sécurisé.

Les documents YAML non valides sont refusés avec une réponse HTTP 400.

### 9.5. Correction B104 — Serveur Flask

**Ancien code :**

```python
app.run(host="0.0.0.0", port=8000, debug=True)
```

**Nouveau code :**

```python
app.run(host="127.0.0.1", port=8000, debug=False)
```

Le serveur de développement n'écoute plus sur toutes les interfaces réseau et son mode debug est désactivé.

Cette modification concerne le serveur de développement Flask et non la configuration Gunicorn du conteneur Docker.

### 9.6. Phase GREEN — Après correction

Commande :

```bash
pytest -v
```

**Résultat obtenu :**

```text
11 passed in 0.44s
```

Les trois tests de sécurité ont réussi, ainsi que les tests fonctionnels existants.

Vérification Ruff :

```bash
ruff check .
```

Résultat :

```text
All checks passed!
```

Vérification Bandit :

```bash
bandit -r app wsgi.py --severity-level medium
```

Résultat :

```text
No issues identified.
```

Bandit n'a détecté aucun problème dans le périmètre analysé après correction.

**Bilan :** les trois vulnérabilités Python identifiées ont été corrigées et les tests de non-régression ont confirmé l'efficacité des modifications.

---

![alt text](captures/image-21.png)
![alt text](captures/image-22.png)
![alt text](captures/image-23.png)
![alt text](captures/image-24.png)
![alt text](captures/image-25.png)

## Étape 10 — Mise à jour des dépendances

### 10.2. Versions avant et après correction

Le fichier `requirements.txt` a été modifié.

| Dépendance | Avant | Après |
|---|---|---|
| Flask | 3.0.3 | 3.1.3 |
| Werkzeug | 3.0.3 | 3.1.9 |
| Jinja2 | 3.1.4 | 3.1.6 |
| Gunicorn | 22.0.0 | 22.0.0 |
| PyYAML | 6.0.2 | 6.0.2 |
| Requests | 2.31.0 | 2.33.0 |

### 10.3. Installation

Commande :

```bash
python -m pip install -r requirements.txt
```

Les nouvelles versions de Flask, Werkzeug, Jinja2 et Requests ont été installées avec succès.

### 10.4. Vérification des dépendances

Commande :

```bash
python -m pip check
```

Résultat :

```text
No broken requirements found.
```

Aucune incompatibilité entre les dépendances installées n'a été détectée.

### 10.5. Nouvel audit de sécurité

Commande :

```bash
pip-audit -r requirements.txt
```

Résultat :

```text
No known vulnerabilities found
```

| Indicateur | Avant | Après |
|---|---|---|
| Signalements pip-audit | 25 | 0 |
| Packages concernés | 4 | 0 |
| Tests Pytest | À vérifier dans l'état initial | 11 réussis après correction |
| Ruff | Une erreur F401 corrigée | Tous les contrôles réussis |
| Bandit | 3 problèmes signalés | Aucun problème détecté |

**Bilan :** les mises à jour ont supprimé les vulnérabilités connues signalées par pip-audit, sans provoquer de régression dans les tests.

---

## Étape 11 — Documentation d'une exception Trivy

### 11.1. Objectif

Créer un fichier `.trivyignore` afin de démontrer la documentation d'une exception de sécurité conformément à la règle R8 de la PSSI VinciTasks.

La règle R8 impose que toute dérogation soit :

- Justifiée.
- Validée par le RSSI.
- Limitée à 30 jours maximum.

### 11.2. Création du fichier

Le fichier `.trivyignore` a été créé à la racine du dépôt.

Une exception fictive commentée a été utilisée pour démontrer le format attendu sans masquer une véritable vulnérabilité.

Exemple de documentation :

```text
# EXEMPLE FICTIF — EXCEPTION NON ACTIVE
# Identifiant : CVE-2026-12345 (fictif)
# Justification : aucun correctif applicable disponible dans cet exemple.
# Mesure compensatoire : surveillance et restriction des acces.
# Valide par : Responsable securite (validation fictive)
# Date de validation : 2026-12-18
# Date d'expiration : 2027-01-17
# Regle R8 : duree maximale de 30 jours.
#
# CVE-2026-12345
```

L'identifiant de CVE est commenté : aucune exception réelle n'est activée par cet exemple.

### 11.3. Risques et limites

Le fichier démontre la méthode de documentation d'une dérogation, mais il ne remplace pas :

- Une validation réelle du RSSI.
- Une analyse de risque.
- Un contrôle automatique des dates d'expiration.
- Une réévaluation de la vulnérabilité avant la fin de la dérogation.

**Bilan :** le format d'exception demandé a été documenté, conformément à l'objectif pédagogique de l'étape 11.

---

## Étape 12 — Matrice de conformité PSSI

Pour chaque règle, la matrice présente :

- Le contrôle automatisé.
- Son emplacement dans le pipeline.
- La preuve produite.
- Les limites et risques résiduels.

### 12.2. Matrice de conformité

| Règle | Contrôle automatisé | Où dans le pipeline | Preuve produite | Limite ou risque résiduel |
|---|---|---|---|---|
| **R1 — Secrets** | Gitleaks | `security.yml`, job `secrets` | Exécution Gitleaks réussie | La révocation sous 24 h n'est pas automatisée. |
| **R2 — Revue de code** | Pull Requests obligatoires, Rulesets, CODEOWNERS | GitHub Rulesets et `.github/CODEOWNERS` | Historique des PR et approbations | Vérifier l'approbation par une personne distincte avant production. |
| **R3 — Vulnérabilités** | pip-audit et Trivy | Jobs `sca` et `image` | pip-audit : zéro vulnérabilité connue | Des vulnérabilités HIGH/CRITICAL ont été signalées dans l'image Docker lors du dernier scan connu. |
| **R4 — Analyse statique** | Bandit et Semgrep | Jobs `bandit` et `sast` | Bandit : aucun problème après correction ; Semgrep exécuté | Vérifier que toutes les anomalies moyennes ou supérieures bloquent le pipeline. |
| **R5 — Conteneurs** | Image slim, utilisateur non-root et Trivy | `Dockerfile` et job `image` | Dockerfile et journaux Trivy | Maintenance de l'image de base et sécurité de l'image finale à confirmer. |
| **R6 — SBOM** | Génération CycloneDX | Job `image` | Étape SBOM configurée | Production et conservation du SBOM pour chaque version livrée à confirmer. |
| **R7 — Moindre privilège** | Permissions GitHub Actions configurées | Workflows et paramètres GitHub | Configuration des permissions | Vérification globale des comptes techniques et des secrets encore nécessaire. |
| **R8 — Dérogations** | `.trivyignore` avec exception fictive commentée | `.trivyignore` | Justification, validation fictive et date d'expiration | Absence de validation RSSI réelle et de contrôle automatique des expirations. |
| **R9 — Tests dynamiques** | **Non couverte** | Aucun job DAST identifié | Aucune preuve DAST | Ajouter OWASP ZAP sur l'environnement de recette avant production. |
| **R10 — Conservation des preuves** | **Non couverte à ce stade de la démonstration** | GitHub Actions | Journaux disponibles | Vérifier et configurer une rétention d'au moins 90 jours pour les journaux et preuves. |

### 12.3. Analyse de conformité

Les règles R1 à R8 sont prises en compte par des contrôles ou des mécanismes de sécurité, mais leur conformité complète n'est pas systématiquement démontrée.

Les règles R9 et R10 nécessitent des actions complémentaires.

**R9 — Tests dynamiques :** ajouter un job DAST avec OWASP ZAP afin d'analyser l'application exécutée sur un environnement de recette.

**R10 — Conservation des preuves :** vérifier la configuration de rétention des journaux GitHub Actions et des artefacts, puis garantir une conservation d'au moins 90 jours.

**Bilan :** la matrice permet de distinguer les contrôles déjà mis en place, les preuves disponibles et les points nécessitant des améliorations.

---

## 3. Synthèse des résultats du TP3C

| Étape | Travail réalisé | Résultat |
|---|---|---|
| 7 | Pipeline de sécurité GitHub Actions | 5 jobs configurés |
| 8 | Analyse des vulnérabilités | 3 problèmes Bandit, 25 signalements pip-audit et 212 vulnérabilités HIGH/CRITICAL dans l'image initiale |
| 9 | Corrections de sécurité et tests TDD | 3 tests de sécurité réussis ; 11 tests au total |
| 10 | Mise à jour des dépendances | 0 vulnérabilité connue signalée par pip-audit |
| 11 | Documentation d'une exception | `.trivyignore` avec exemple fictif commenté |
| 12 | Matrice de conformité PSSI | R1 à R8 partiellement prises en compte ; R9 et R10 non démontrées |

### Résultats finaux des vérifications locales

```text
pytest -v
11 passed in 0.44s

ruff check .
All checks passed!

pip-audit -r requirements.txt
No known vulnerabilities found

python -m pip check
No broken requirements found.

bandit -r app wsgi.py --severity-level medium
No issues identified.
```

Ces résultats démontrent la validation locale du code Python et des dépendances mises à jour.

Ils ne constituent pas une validation complète de la sécurité de l'image Docker ou de l'ensemble des contrôles de déploiement.

---


## Jour 4 – DAST, non-régression, performance du pipeline


## Autres captures

![alt text](captures/image-15.png)
![alt text](captures/image-16.png)

