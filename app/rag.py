from pathlib import Path
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.config import DATA_DIR

class LocalKnowledgeBase:
    """Small local retrieval baseline; upgrade to embeddings/vector DB for production."""
    def __init__(self):
        path = DATA_DIR / "security_notes.md"
        raw = path.read_text(encoding="utf-8") if path.exists() else ""
        self.chunks = [c.strip() for c in re.split(r"\n(?=## )", raw) if c.strip()]
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.chunks) if self.chunks else None

    def retrieve(self, query: str, top_k: int = 2):
        if self.matrix is None:
            return []
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix)[0]
        indices = scores.argsort()[::-1][:top_k]
        return [{"text": self.chunks[i], "score": round(float(scores[i]), 3)} for i in indices if scores[i] > 0]
