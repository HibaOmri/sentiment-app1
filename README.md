# sentiment-app : dépôt du binôme

21-10-2026

Application fil rouge du cours *Développement et déploiement d'applications intelligentes*.
Ce dépôt grandit chaque semaine ; la semaine 1 met en place le cadrage et l'environnement.

## Installation locale

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Pour le RAG du TP7, installer de préférence PyTorch CPU avant les dépendances.
Le modèle d’embedding doit être téléchargé une fois avant d’activer le mode hors ligne.
Ollama doit servir un modèle indiqué dans `.env`.

```powershell
python -m pip install torch --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('ibm-granite/granite-embedding-107m-multilingual')"
ollama pull qwen2.5:3b
python verif_tp7.py
python -m rag.ingest
python -m uvicorn api.main:app --port 8000
```

Pour utiliser un modèle déjà présent sur disque, définir `EMB_MODEL` avec son chemin dans `.env`.
Le modèle de repli `llama3.2:1b` peut être sélectionné avec `LLM_MODEL`.
Les variables de session ont priorité sur `.env`.

## Docker Compose, TP6

Copier le modèle de sentiment dans `models/sentiment.joblib`, puis créer `.env` depuis `.env.example`.

```powershell
docker compose up -d --build --wait
python scripts/smoke_test.py --no-build
docker compose --profile tracking up -d mlflow
docker compose --profile tracking down
```

La pile Compose expose l’API sur 8000 et Streamlit sur 8501 par défaut. Le profil `tracking` ajoute MLflow.
Le conteneur API du TP6 désactive le RAG avec `RAG_ENABLED=0`. Pour le TP7, lancer l’API localement avec les dépendances RAG et Ollama.
Les rapports sont dans `docs/RAPPORT_TP6.md` et `docs/RAPPORT_TP7.md`.

## Vérifier son installation

```bash
python scripts/check_setup.py    # diagnostic lisible : versions, dossiers, Git
pytest -q                        # mêmes vérifications sous forme de tests
```

La démarche complète de test, étape par étape, est dans `TESTS.md`.

## Structure

```text
sentiment-app/
├── README.md
├── TP1-ENONCE.md    # énoncé du TP de la semaine 1
├── TESTS.md         # démarche à suivre pour le test
├── requirements.txt
├── .gitignore
├── data/            # jeux de données (versionnés par DVC à partir de la semaine 7)
├── models/          # modèles entraînés (jamais dans Git)
├── app/             # API FastAPI (semaine 3)
├── ui/              # Streamlit (semaine 5)
├── tests/           # pytest (semaine 1 : tests d'environnement)
├── scripts/         # utilitaires (check_setup, nouveau cas de cadrage)
└── docs/cadrage/    # fiches de cadrage du TP1
```

## Membres du binôme

| Rôle | Nom | Identifiant GitHub | Travail de la semaine 1 |
| --- | --- | --- | --- |
| Membre A | [Nom 1] | [@login] | |
| Membre B | [Nom 2] | [@login] | |
