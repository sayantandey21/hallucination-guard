import re
from typing import Dict, List, Tuple

import numpy as np
import torch
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from transformers import AutoModelForSequenceClassification, AutoTokenizer

MODEL_NAME = "cross-encoder/nli-deberta-v3-small"


def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts plain text from an uploaded Streamlit PDF file."""
    reader = PdfReader(uploaded_file)
    pages = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text.strip())
    return "\n\n".join(pages)


def split_into_sentences(text: str) -> List[str]:
    """Splits text into clean, atomic sentences for claim verification."""
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []
    raw_sentences = re.split(r"(?<=[.!?])\s+", cleaned)
    return [s.strip() for s in raw_sentences if len(s.strip()) > 8]


def chunk_source_text(text: str, max_sentences_per_chunk: int = 2) -> List[str]:
    """Groups source sentences into overlapping evidence windows."""
    sentences = split_into_sentences(text)
    if not sentences:
        return []
    if len(sentences) <= max_sentences_per_chunk:
        return [" ".join(sentences)]

    chunks = []
    for i in range(len(sentences)):
        window = sentences[i : i + max_sentences_per_chunk]
        chunks.append(" ".join(window))
    return chunks


class HallucinationVerifier:
    def __init__(self, model_name: str = MODEL_NAME):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.model.to(self.device)
        self.model.eval()

        # Map model output indices to canonical labels safely
        self.id2label = {
            idx: label.lower() for idx, label in self.model.config.id2label.items()
        }

    def _retrieve_best_evidence(
        self, claims: List[str], chunks: List[str]
    ) -> List[Tuple[str, float]]:
        """Finds the most relevant source chunk for each claim using TF-IDF cosine similarity."""
        if not chunks:
            return [("", 0.0) for _ in claims]

        vectorizer = TfidfVectorizer(stop_words="english")
        corpus = chunks + claims
        try:
            tfidf_matrix = vectorizer.fit_transform(corpus)
        except ValueError:
            # Fallback if text only contains stop words
            return [(chunks[0], 0.0) for _ in claims]

        chunk_vecs = tfidf_matrix[: len(chunks)]
        claim_vecs = tfidf_matrix[len(chunks) :]
        sim_matrix = cosine_similarity(claim_vecs, chunk_vecs)

        results = []
        for row in sim_matrix:
            best_idx = int(np.argmax(row))
            results.append((chunks[best_idx], float(row[best_idx])))
        return results

    def _score_pair(self, premise: str, hypothesis: str) -> Dict[str, float]:
        """Runs NLI forward pass on a (premise, hypothesis) pair."""
        inputs = self.tokenizer(
            premise,
            hypothesis,
            return_tensors="pt",
            truncation=True,
            max_length=512,
            padding=True,
        ).to(self.device)

        with torch.no_grad():
            logits = self.model(**inputs).logits
            probs = torch.softmax(logits, dim=-1).squeeze(0).cpu().numpy()

        scores = {"entailment": 0.0, "neutral": 0.0, "contradiction": 0.0}
        for idx, prob in enumerate(probs):
            raw_label = self.id2label.get(idx, "")
            if "entail" in raw_label:
                scores["entailment"] = float(prob)
            elif "contra" in raw_label:
                scores["contradiction"] = float(prob)
            else:
                scores["neutral"] = float(prob)
        return scores

    def verify(
        self, source_text: str, ai_answer: str, entail_threshold: float = 0.55, contra_threshold: float = 0.50
    ) -> Dict:
        """Runs the full claim-level hallucination detection pipeline."""
        chunks = chunk_source_text(source_text, max_sentences_per_chunk=2)
        claims = split_into_sentences(ai_answer)

        if not chunks or not claims:
            return {
                "faithfulness_score": 0.0,
                "counts": {"Supported": 0, "Ambiguous": 0, "Hallucinated": 0},
                "results": [],
            }

        evidence_pairs = self._retrieve_best_evidence(claims, chunks)
        detailed_results = []
        counts = {"Supported": 0, "Ambiguous": 0, "Hallucinated": 0}
        weighted_score_sum = 0.0

        for claim, (evidence, sim_score) in zip(claims, evidence_pairs):
            nli_scores = self._score_pair(evidence, claim)

            p_entail = nli_scores["entailment"]
            p_contra = nli_scores["contradiction"]
            p_neutral = nli_scores["neutral"]

            if p_contra >= contra_threshold and p_contra >= p_entail:
                verdict = "Hallucinated"
                confidence = p_contra
                weighted_score_sum += 0.0
            elif p_entail >= entail_threshold:
                verdict = "Supported"
                confidence = p_entail
                weighted_score_sum += 1.0
            else:
                verdict = "Ambiguous"
                confidence = max(p_neutral, p_entail, p_contra)
                weighted_score_sum += 0.4

            counts[verdict] += 1
            detailed_results.append(
                {
                    "claim": claim,
                    "evidence": evidence,
                    "verdict": verdict,
                    "confidence": round(confidence * 100, 1),
                    "entailment": round(p_entail * 100, 1),
                    "neutral": round(p_neutral * 100, 1),
                    "contradiction": round(p_contra * 100, 1),
                    "retrieval_sim": round(sim_score * 100, 1),
                }
            )

        faithfulness = round((weighted_score_sum / len(claims)) * 100, 1)
        return {
            "faithfulness_score": faithfulness,
            "counts": counts,
            "results": detailed_results,
        }