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

Contrôle

Objectif

Ruff

Vérifier la qualité et le style du code Python

Tests Python 3.11

Vérifier le fonctionnement de l'application sous Python 3.11

Tests Python 3.12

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





## Étape 12 — Matrice de conformité PSSI

| Règle | Contrôle automatisé | Où dans le pipeline | Preuve produite | Limite ou risque résiduel |
|---|---|---|---|---|
| **R1 — Secrets** | Gitleaks : détection automatique des secrets | `security.yml` — job `secrets` | Exécution réussie de Gitleaks dans GitHub Actions | La révocation des secrets exposés sous 24 h n'est pas automatisée. |
| **R2 — Revue de code** | Protection de `main`, Pull Requests obligatoires et CODEOWNERS | GitHub Rulesets et `.github/CODEOWNERS` | Historique des PR et contrôles de validation | Vérifier qu'une personne distincte approuve chaque changement avant déploiement. |
| **R3 — Vulnérabilités** | pip-audit et Trivy pour les dépendances et images Docker | `security.yml` — jobs `sca` et `image` | pip-audit : aucune vulnérabilité connue après correction | Le dernier scan Trivy connu signalait encore des vulnérabilités HIGH/CRITICAL dans l'image Docker. |
| **R4 — Analyse du code** | Bandit et Semgrep : analyse statique de sécurité | `security.yml` — jobs `bandit` et `sast` | Bandit : aucune anomalie après correction ; exécution Semgrep | Vérifier que toutes les anomalies de sévérité moyenne ou supérieure bloquent la pipeline. |
| **R5 — Sécurité Docker** | Image `python:3.12-slim`, utilisateur non-root et analyse Trivy | `Dockerfile` et `security.yml` — job `image` | Dockerfile et résultats du scan Trivy | Maintenance de l'image de base et absence de vulnérabilités bloquantes à confirmer. |
| **R6 — SBOM** | Génération d'un SBOM au format CycloneDX | `security.yml` — job `image` | Étape de génération SBOM et artefact GitHub Actions, si produit | Vérifier la génération et la conservation d'un SBOM pour chaque version livrée. |
| **R7 — Moindre privilège** | Permissions GitHub Actions configurées et utilisation des secrets GitHub | Workflows `.github/workflows/` et paramètres GitHub | Configuration des permissions des workflows | Les droits de tous les comptes techniques et le stockage des secrets restent à vérifier. |
| **R8 — Dérogations** | Fichier `.trivyignore` contenant une exception fictive commentée | `.trivyignore` | Justification, validation fictive et expiration à 30 jours | Pas de validation RSSI réelle ni de contrôle automatique des expirations. |
| **R9 — Tests dynamiques** | **Non couverte** : aucun contrôle DAST démontré | Aucun job DAST identifié | Aucune preuve de test dynamique | Ajouter OWASP ZAP sur un environnement de recette avant déploiement en production. |
| **R10 — Conservation des preuves** | **Non couverte** : rétention de 90 jours non démontrée | GitHub Actions — journaux et artefacts | Journaux et résultats d'exécution disponibles | Configurer et vérifier une conservation d'au moins 90 jours. |

### Conclusion

Le pipeline VinciTasks couvre partiellement les règles R1 à R8 grâce aux contrôles GitHub Actions, Gitleaks, Bandit, Semgrep, pip-audit, Trivy, CODEOWNERS et au fichier `.trivyignore`.

Les règles R9 et R10 ne sont pas encore couvertes ou démontrées.

Les améliorations prioritaires sont :
- Ajouter un contrôle DAST avec OWASP ZAP.
- Configurer la conservation des journaux et artefacts pendant au moins 90 jours.
- Corriger les vulnérabilités HIGH/CRITICAL restantes dans l'image Docker.
- Vérifier le blocage des anomalies de sécurité et les approbations requises.
- Formaliser la validation RSSI et le suivi des exceptions.


## Jour 4 – DAST, non-régression, performance du pipeline

![alt text](captures/image-15.png)
![alt text](captures/image-16.png)