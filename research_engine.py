"""
Research Engine Module
Handles data loading, filtering, and search across frequency databases.
"""

import pandas as pd
import numpy as np
from pathlib import Path


DATA_DIR = Path(__file__).parent


def load_frequencies() -> pd.DataFrame:
    path = DATA_DIR / "frequencies_database.csv"
    df = pd.read_csv(path)
    df["frequency_hz"] = pd.to_numeric(df["frequency_hz"], errors="coerce")
    return df.dropna(subset=["frequency_hz"])


def load_brainwaves() -> pd.DataFrame:
    path = DATA_DIR / "brainwave_database.csv"
    return pd.read_csv(path)


def load_papers() -> pd.DataFrame:
    path = DATA_DIR / "research_papers.csv"
    return pd.read_csv(path)


def search_frequencies(df: pd.DataFrame, query: str) -> pd.DataFrame:
    """Full-text search across condition, category, mechanism, and summary."""
    if not query.strip():
        return df
    q = query.lower()
    mask = (
        df["condition"].str.lower().str.contains(q, na=False) |
        df["category"].str.lower().str.contains(q, na=False) |
        df["mechanism_hypothesis"].str.lower().str.contains(q, na=False) |
        df["research_summary"].str.lower().str.contains(q, na=False)
    )
    return df[mask]


def filter_by_evidence(df: pd.DataFrame, evidence_types: list) -> pd.DataFrame:
    if not evidence_types:
        return df
    return df[df["evidence_type"].isin(evidence_types)]


def filter_by_frequency_range(df: pd.DataFrame, min_hz: float, max_hz: float) -> pd.DataFrame:
    return df[(df["frequency_hz"] >= min_hz) & (df["frequency_hz"] <= max_hz)]


def get_frequency_detail(df: pd.DataFrame, frequency_hz: float, tolerance: float = 5) -> pd.DataFrame:
    """Get all research entries near a specific frequency."""
    return df[np.abs(df["frequency_hz"] - frequency_hz) <= tolerance]


def get_condition_summary(df: pd.DataFrame, condition: str) -> pd.DataFrame:
    """Get all frequency entries for a specific condition."""
    return df[df["condition"].str.lower().str.contains(condition.lower(), na=False)]


def get_category_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Summary statistics by category."""
    return df.groupby("category").agg(
        entries=("condition", "count"),
        avg_freq=("frequency_hz", "mean"),
        min_freq=("frequency_hz", "min"),
        max_freq=("frequency_hz", "max"),
    ).reset_index().sort_values("entries", ascending=False)


EVIDENCE_HIERARCHY = {
    "Experimental research": 4,
    "Brainwave entrainment research": 3,
    "Sound therapy hypothesis": 2,
    "Traditional sound-therapy association": 1,
}

EVIDENCE_COLORS = {
    "Experimental research": "#00FF7F",
    "Brainwave entrainment research": "#00BFFF",
    "Sound therapy hypothesis": "#FFD700",
    "Traditional sound-therapy association": "#DEB887",
}

EVIDENCE_ICONS = {
    "Experimental research": "🔬",
    "Brainwave entrainment research": "🧠",
    "Sound therapy hypothesis": "🔮",
    "Traditional sound-therapy association": "🕉️",
}
