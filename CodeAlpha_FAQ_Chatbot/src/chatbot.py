"""Retrieval-based FAQ chatbot using TF-IDF and cosine similarity."""
from __future__ import annotations
import csv
import re
from pathlib import Path
from typing import Dict, List, Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DEFAULT_DATA = Path(__file__).resolve().parents[1] / "data" / "faqs.csv"


def preprocess(text: str) -> str:
    """Normalize text while preserving meaningful words and numbers."""
    text = str(text).lower().strip()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z0-9\s']", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def load_faqs(path: str | Path = DEFAULT_DATA) -> List[Dict[str, str]]:
    """Load and validate FAQ records from a CSV file."""
    records: List[Dict[str, str]] = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"question", "answer", "category"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"FAQ CSV must contain columns: {', '.join(sorted(required))}")
        for row in reader:
            question, answer = row["question"].strip(), row["answer"].strip()
            if question and answer:
                records.append({
                    "question": question,
                    "answer": answer,
                    "category": row.get("category", "General").strip() or "General"
                })
    if not records:
        raise ValueError("The FAQ knowledge base is empty.")
    return records


class FAQChatbot:
    """Finds the closest FAQ question and returns its curated answer."""

    def __init__(self, faqs: List[Dict[str, str]], threshold: float = 0.22):
        if not faqs:
            raise ValueError("At least one FAQ is required.")
        self.faqs = faqs
        self.threshold = threshold
        self.questions = [faq["question"] for faq in faqs]
        self.vectorizer = TfidfVectorizer(
            preprocessor=preprocess,
            stop_words="english",
            ngram_range=(1, 2),
            sublinear_tf=True
        )
        self.question_matrix = self.vectorizer.fit_transform(self.questions)

    def get_answer(self, user_question: str) -> Dict[str, Any]:
        """Return answer, best question, confidence and match status."""
        if not user_question or not user_question.strip():
            return {"matched": False, "answer": "", "question": "", "confidence": 0.0}
        query_vector = self.vectorizer.transform([user_question])
        scores = cosine_similarity(query_vector, self.question_matrix).flatten()
        best_index = int(scores.argmax())
        confidence = float(scores[best_index])
        faq = self.faqs[best_index]
        return {
            "matched": confidence >= self.threshold,
            "answer": faq["answer"],
            "question": faq["question"],
            "category": faq["category"],
            "confidence": confidence
        }

    def top_matches(self, user_question: str, limit: int = 3) -> List[Dict[str, Any]]:
        """Return the top candidate FAQs for inspection/debugging."""
        query_vector = self.vectorizer.transform([user_question])
        scores = cosine_similarity(query_vector, self.question_matrix).flatten()
        indices = scores.argsort()[::-1][:limit]
        return [
            {"question": self.faqs[i]["question"], "score": float(scores[i])}
            for i in indices
        ]
