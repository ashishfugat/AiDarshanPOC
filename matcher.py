# matcher.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import pandas as pd

def _similarity_percent(text_a, text_b):
    """Return similarity percentage (0-100) using TF-IDF cosine similarity."""
    vect = TfidfVectorizer().fit_transform([text_a, text_b])
    sim = cosine_similarity(vect[0:1], vect[1:2])[0][0]
    return float(sim * 100)

def match_darshan(devotees, temple_slots):
    """
    For each devotee, compute similarity to each temple slot,
    adjust by crowd factor, and return ranked list.
    Returns dict: { devotee_name: [ (slot, similarity, crowd, adjusted_fit), ... ] }
    """
    results = {}
    for d in devotees:
        d_text = d.get("preferences", "")
        slot_scores = []
        for s in temple_slots:
            s_text = s.get("features", "")
            similarity = _similarity_percent(d_text, s_text)  # 0..100
            crowd = float(s.get("Crowd", 0))  # 0..100
            # Adjust score: higher crowd reduces adjusted fit.
            # Formula: adjusted = similarity * (1 - crowd/100)
            adjusted = similarity * (1.0 - crowd / 100.0)
            # Ensure adjusted is within 0..100
            adjusted = max(0.0, min(100.0, adjusted))
            slot_scores.append((s["slot"], similarity, crowd, adjusted))
        # sort by adjusted fit descending
        ranked = sorted(slot_scores, key=lambda x: x[3], reverse=True)
        results[d["name"]] = ranked
    return results
