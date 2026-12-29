# TP6 — Conteneurisation de l’API avec Docker Compose

Binôme non renseigné. Le modèle existant est `models/sentiment.joblib`, conservé hors Git et monté en lecture seule.

## 1. Mesures

Les builds Docker ont été tentés avec le client Docker 29.1.3 et Compose 2.40.3.

| Mesure | Résultat |
|---|---|
| Contexte API avec `.dockerignore` | 9,06 kB lors du premier build Compose |
| Contexte v1 sans exclusion | Non mesuré pour éviter d’envoyer `.env` et les environnements locaux |
| Présence de `.env` dans une image v1 reconstruite | Non vérifiée |
| Taille v1 locale préexistante | 141 235 816 octets |
| Taille v2 locale préexistante | 137 807 611 octets |
| Taille v3 locale préexistante | 141 734 410 octets |
| Durée de build à froid et après modification | Non mesurée avec succès |
| Tests API et conformité | 32 réussis, 1 avertissement de dépréciation |

Les tailles proviennent de `docker image inspect` sur les images déjà présentes sur le poste. Elles ne démontrent pas que ces images correspondent aux fichiers modifiés dans ce dépôt.

## 2. Test de réception

Le test de réception Compose 9/9 reste non validé. Les deux constructions en ligne ont échoué pendant le téléchargement des dépendances. Une construction hors ligne a installé les dépendances, puis Docker a échoué lors de la copie de l’environnement virtuel avec `read-only file system`.

Les contrôles de l’API et les contrôles statiques de conformité ont réussi avec `python -m pytest -q tests/test_api.py tests/test_tp6_conformite.py`.

Un essai local hors conteneurs a confirmé les codes 200 pour `/health`, deux prédictions et la santé Streamlit, ainsi que 422 pour un texte vide. Les prédictions étaient POSITIVE avec 0,777 et NEGATIVE avec 0,747. Cet essai ne valide pas les contrôles de santé Docker ni les permissions du conteneur.

La suite des tests antérieurs et du TP6 donne 110 réussites, 7 échecs attendus et 1 échec sur le nombre d’auteurs Git. Un seul auteur figure dans l’historique. Le jeu d’or absent du dépôt initial a été constitué de 26 avis de démonstration. Les 7 erreurs franches observées sont déclarées dans sa colonne `erreur_connue`.

## 3. Questions de compréhension

**Q1. Cache.** En v1, `COPY . .` précède l’installation. Une modification du code change le contenu copié et invalide la couche suivante. En v2, le fichier de dépendances est copié et installé avant le code. Une modification de `api/main.py` ne change donc pas la clé de cache de l’installation. Modifier le fichier de dépendances invalide cette couche et les suivantes.

**Q2. Réseau.** Dans le conteneur, une écoute sur `127.0.0.1` serait limitée à sa boucle locale. `0.0.0.0` accepte les connexions sur les interfaces du conteneur, dont le port publié. Dans `ui`, `localhost` désigne le conteneur de l’interface. Le DNS du réseau Compose résout `api` vers le service API.

**Q3. Multi-étapes.** Les images locales préexistantes donnent une v3 plus grande de 3 926 799 octets que la v2. Cette comparaison ne permet pas de conclure sur les builds de ce dépôt. Python, NumPy, SciPy et scikit-learn occupent l’essentiel de l’image. Une construction multi-étapes réduit surtout la taille lorsque les compilateurs, en-têtes et fichiers de construction restent dans l’étape de compilation.

**Q4. Modèle.** Le volume permet de remplacer le modèle sans reconstruire l’image et évite de dupliquer un artefact volumineux dans chaque image. Il impose de fournir le fichier sur chaque hôte et rend la version déployée dépendante du contenu du volume. Pour un déploiement immuable avec un modèle validé et versionné, on peut embarquer l’artefact dans une image dédiée.

**Q5. Secrets.** Sans `.dockerignore`, `.env` peut être incorporé dans une couche et les environnements virtuels ou données peuvent gonfler le contexte. Une clé doit être fournie à l’exécution par un gestionnaire de secrets ou un secret monté en lecture seule. Elle ne doit apparaître ni dans le Dockerfile ni dans Git.

## 4. Difficultés

Le premier build a rencontré `pip._vendor.urllib3.exceptions.ReadTimeoutError: HTTPSConnectionPool(host='files.pythonhosted.org', port=443): Read timed out.` Le délai pip des images a été augmenté à 120 secondes avant la nouvelle tentative.

La tentative hors ligne a rencontré `write /var/lib/docker/buildkit/containerd-overlayfs/metadata_v2.db: read-only file system`. Le redémarrage de Docker Desktop n’a pas rétabli le moteur, qui répondait ensuite avec une erreur HTTP 500. Aucune réinitialisation des données Docker n’a été effectuée.

## 5. Extension

Extension autonome non réalisée. La configuration principale utilise le volume demandé.

## 6. Répartition du travail

Identités et contributions du binôme non communiquées. Les fichiers ont été intégrés et les vérifications lancées avec l’aide de Codex.
