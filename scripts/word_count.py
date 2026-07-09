"""
Lyrics Analytics Framework

Builds a word-frequency dataset from song lyrics.

Input:
    songs_ttptd.csv

Output:
    word_frequency_ttpd.csv

Author: Daniela Itriago
Case Study: Taylor Swift — The Tortured Poets Department
"""

import re
from collections import Counter

import nltk
import pandas as pd
from nltk.corpus import stopwords


def load_data(filepath: str) -> pd.DataFrame:
    """Load the lyrics dataset."""
    return pd.read_csv(filepath)


def clean_text(text: str) -> list[str]:
    """
    Clean and tokenize lyrics.

    - Lowercase
    - Remove punctuation
    - Remove English stopwords
    """

    stop_words = set(stopwords.words("english"))

    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)

    words = text.split()

    return [word for word in words if word not in stop_words]


def build_word_frequency(df: pd.DataFrame) -> pd.DataFrame:
    """Generate word frequency by song."""

    rows = []

    for _, row in df.iterrows():

        words = clean_text(str(row["lyrics"]))

        counts = Counter(words)

        for word, count in counts.items():

            rows.append(
                {
                    "word": word,
                    "song_name": row["song_name"],
                    "album": row["album"],
                    "word_count_song": count,
                }
            )

    return pd.DataFrame(rows)


def main():

    nltk.download("stopwords", quiet=True)

    lyrics = load_data("songs_ttpd.csv")

    output = build_word_frequency(lyrics)

    output.to_csv("word_frequency_ttpd.csv", index=False)

    print("✓ word_frequency_ttpd.csv generated successfully")


if __name__ == "__main__":
    main()
