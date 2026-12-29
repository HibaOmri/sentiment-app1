"""Contrats de données du RAG : la réponse du modèle, la requête et la réponse de l'API."""
from pydantic import BaseModel, Field, model_validator


class Citation(BaseModel):
    source: str = Field(max_length=120, description="nom du fichier du passage cité")
    section: str = Field(default="", max_length=120, description="titre de la section du passage")
    extrait: str = Field(min_length=1, max_length=100, description="extrait court recopié mot pour mot")


class RagAnswer(BaseModel):
    reponse: str = Field(max_length=180, description="une phrase courte en français")
    citations: list[Citation] = Field(default_factory=list, max_length=1)
    confiance: float = Field(ge=0.0, le=1.0, description="confiance entre 0 et 1")
    hors_corpus: bool = Field(description="vrai si les passages ne permettent pas de répondre")

    @model_validator(mode="after")
    def coherence(self) -> "RagAnswer":
        if self.hors_corpus and self.citations:
            raise ValueError("une abstention (hors_corpus vrai) ne doit citer aucun passage")
        if not self.hors_corpus and not self.citations:
            raise ValueError("une réponse fondée (hors_corpus faux) doit citer au moins un passage")
        return self


class RagRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    tp: str | None = Field(default=None, description="filtre facultatif, par exemple TP7")
    k: int = Field(default=4, ge=1, le=10, description="nombre de passages retrouvés")


class Source(BaseModel):
    source: str
    section: str
    tp: str
    score: float


class RagResponse(BaseModel):
    answer: RagAnswer
    sources: list[Source]
    llm_appele: bool
    citations_rejetees: int
    latence_s: float
