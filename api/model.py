import logging
import os
from pathlib import Path

import joblib

logger = logging.getLogger("uvicorn.error")
MODEL_PATH = Path(os.getenv("MODEL_PATH", str(Path(__file__).resolve().parents[1] / "models" / "sentiment.joblib")))
SEUIL_ABSTENTION = 0.60

def load_model(path: Path | None = None):
    chemin = Path(path) if path else MODEL_PATH
    if not chemin.exists():
        raise FileNotFoundError(f"{chemin} non trouvé")
    modele = joblib.load(chemin)
    logger.info("Modèle chargé depuis %s", chemin)
    return modele

model = load_model()

def predict(text: str) -> dict:
    proba = model.predict_proba([text])[0]
    score = max(proba)
    if score < SEUIL_ABSTENTION:
        return {"label": "INDETERMINE", "score": float(score)}
    return {"label": model.classes_[proba.argmax()].upper(), "score": float(score)}
