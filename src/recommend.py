"""
Netflix Recommendation Engine - Python reproduction of the Excel model.

Steps (same as the workbook):
1. Total Minutes Watched = Episodes Watched x Avg Episode Length (m)
2. Pivot to a subscriber-by-show matrix of total minutes
3. Pearson correlation between every pair of shows (Excel CORREL)
4. Recommend the shows most strongly correlated with what a subscriber watches

Usage:
    python src/recommend.py                      # correlation matrix + recommendations for every show
    python src/recommend.py "Stranger Things"    # recommendations for one show
"""
import sys
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "raw_viewing_data.csv"
THRESHOLD = 0.7  # strong positive correlation


def load_matrix(path=DATA):
    df = pd.read_csv(path)
    df["Total Minutes Watched"] = df["Episodes Watched"] * df["Avg Episode Length (m)"]
    return df.pivot_table(index="Subscriber ID", columns="Show Name",
                          values="Total Minutes Watched", aggfunc="sum")


def recommend(corr, show, threshold=THRESHOLD):
    scores = corr[show].drop(show).sort_values(ascending=False)
    return scores[scores >= threshold]


def main():
    corr = load_matrix().corr()
    shows = [sys.argv[1]] if len(sys.argv) > 1 else list(corr.columns)
    if len(sys.argv) == 1:
        print("Correlation matrix (Pearson):")
        print(corr.round(2).to_string(), "\n")
    for show in shows:
        if show not in corr.columns:
            sys.exit(f"Unknown show: {show}. Options: {', '.join(corr.columns)}")
        recs = recommend(corr, show)
        if recs.empty:
            print(f"{show}: no strongly correlated shows - use popularity or genre instead")
        else:
            print(f"{show}: " + ", ".join(f"{s} (r={r:.2f})" for s, r in recs.items()))


if __name__ == "__main__":
    main()
