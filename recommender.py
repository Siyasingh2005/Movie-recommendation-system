"""
recommender.py

Content-based movie recommendation engine.
Uses TF-IDF vectorization on movie genres and cosine similarity
to find and rank movies similar to a given title.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:
    def __init__(self, csv_path="movies.csv"):
        self.df = pd.read_csv(csv_path)

        # Genres are pipe-separated (e.g. "Adventure|Animation|Comedy").
        # Replace the pipe with a space so TF-IDF treats each genre as a token.
        self.df["genres_clean"] = self.df["genres"].fillna("").str.replace("|", " ", regex=False)

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(self.df["genres_clean"])

        # Precompute similarity between every pair of movies once at startup
        self.similarity_matrix = cosine_similarity(self.tfidf_matrix)

        # Map lowercase title -> dataframe index for fast lookup
        self.title_to_index = {
            title.lower(): idx for idx, title in enumerate(self.df["title"])
        }

    def get_all_titles(self):
        """Return the list of all movie titles, sorted alphabetically."""
        return sorted(self.df["title"].tolist())

    def recommend(self, title, top_n=5):
        """
        Return the top_n movies most similar to `title` based on genre
        similarity. Returns an empty list if the title isn't found.
        """
        key = title.strip().lower()
        if key not in self.title_to_index:
            return []

        idx = self.title_to_index[key]
        scores = list(enumerate(self.similarity_matrix[idx]))

        # Sort by similarity score, descending, excluding the movie itself
        scores = sorted(scores, key=lambda x: x[1], reverse=True)
        scores = [s for s in scores if s[0] != idx][:top_n]

        recommendations = []
        for movie_idx, score in scores:
            row = self.df.iloc[movie_idx]
            recommendations.append(
                {
                    "title": row["title"],
                    "genres": row["genres"],
                    "similarity": round(float(score), 3),
                }
            )
        return recommendations
