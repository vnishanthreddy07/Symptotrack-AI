from __future__ import annotations

import os
import pickle
import re
from collections import Counter
from pathlib import Path

import google.generativeai as genai
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "Dataset" / "Symptom2Disease.csv"
MODEL_DIR = BASE_DIR / "model"
MODEL_PATH = MODEL_DIR / "symptom_classifier.pkl"

MIN_SIMILARITY = 0.22
MIN_QUERY_LENGTH = 3


def normalize_text(text: str) -> str:
    text = (text or "").strip().lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def load_dataset(dataset_path: Path) -> tuple[list[str], list[str]]:
    dataset = pd.read_csv(dataset_path, usecols=["label", "text"]).dropna()
    texts = [normalize_text(value) for value in dataset["text"].astype(str).tolist()]
    labels = [str(value).strip() for value in dataset["label"].tolist()]
    filtered = [(text, label) for text, label in zip(texts, labels) if text and label]
    if not filtered:
        raise ValueError("The dataset is empty after preprocessing.")
    return [row[0] for row in filtered], [row[1] for row in filtered]


def build_symptom_vocabulary(texts: list[str]) -> set[str]:
    token_counts: Counter[str] = Counter()
    for text in texts:
        token_counts.update(token for token in text.split() if len(token) > 2)
    return {token for token, count in token_counts.items() if count >= 2}


def train_or_load_model(force_retrain: bool = False) -> dict:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    if MODEL_PATH.exists() and not force_retrain:
        with MODEL_PATH.open("rb") as model_file:
            return pickle.load(model_file)

    texts, labels = load_dataset(DATASET_PATH)
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    text_vectors = vectorizer.fit_transform(texts)
    symptom_vocabulary = build_symptom_vocabulary(texts)

    model_data = {
        "vectorizer": vectorizer,
        "text_vectors": text_vectors,
        "labels": labels,
        "texts": texts,
        "symptom_vocabulary": symptom_vocabulary,
    }

    with MODEL_PATH.open("wb") as model_file:
        pickle.dump(model_data, model_file)

    return model_data


def is_valid_symptom_query(query: str, symptom_vocabulary: set[str]) -> tuple[bool, str]:
    normalized_query = normalize_text(query)
    if len(normalized_query) < MIN_QUERY_LENGTH:
        return False, "Please enter your symptoms in a little more detail."

    tokens = [token for token in normalized_query.split() if len(token) > 2]
    if not tokens:
        return False, "Please describe symptoms like fever, cough, body pain, headache, or nausea."

    symptom_matches = sum(1 for token in tokens if token in symptom_vocabulary)
    match_ratio = symptom_matches / len(tokens)
    if symptom_matches == 0 or match_ratio < 0.25:
        return False, "That does not look like a symptom description. Please enter symptoms only."

    return True, normalized_query


def predict_disease(query: str) -> tuple[bool, str, str]:
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key and api_key.strip() != "your_api_key_here":
        try:
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel('gemini-2.5-flash')
            prompt = (
                f"You are a helpful medical assistant AI. A user is describing their symptoms: '{query}'.\n"
                "First, analyze these symptoms. Then, provide a likely predicted condition or a few possibilities. "
                "Keep your response concise, empathetic, and informative.\n\n"
                "At the end of your response, ALWAYS include a disclaimer stating that this is not a medical diagnosis and that they should confirm with a doctor. "
            )
            response = model.generate_content(prompt)
            if response.text:
                return True, response.text, "AI Predicted Condition"
        except Exception as e:
            print(f"Gemini API Error: {e}")
            pass

    model_data = train_or_load_model()
    is_valid, normalized_or_message = is_valid_symptom_query(
        query,
        model_data["symptom_vocabulary"],
    )
    if not is_valid:
        return False, normalized_or_message, ""

    query_vector = model_data["vectorizer"].transform([normalized_or_message])
    similarity_scores = cosine_similarity(query_vector, model_data["text_vectors"])[0]
    best_index = int(similarity_scores.argmax())
    best_score = float(similarity_scores[best_index])

    if best_score < MIN_SIMILARITY:
        return False, "I could not confidently match those symptoms. Please add more specific symptoms.", ""

    predicted_disease = model_data["labels"][best_index]
    matched_example = model_data["texts"][best_index]
    response = (
        f"Predicted condition: {predicted_disease}. "
        f"Closest symptom match: {matched_example}. "
        "This is not a medical diagnosis, so please confirm with a doctor."
    )
    return True, response, predicted_disease
