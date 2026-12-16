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

## Jour 4 – DAST, non-régression, performance du pipeline

![alt text](captures/image-15.png)
![alt text](captures/image-16.png)