
import joblib
import numpy as np
import pandas as pd
from pathlib import Path


# Locate saved model artifacts
BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "svd_recommender.joblib"


class MovieRecommender:

    def __init__(self):

        # Load trained artifacts
        self.artifacts = joblib.load(MODEL_PATH)

        self.predicted_ratings = self.artifacts["predicted_ratings"]
        self.user_ids = self.artifacts["user_ids"]
        self.movie_ids = self.artifacts["movie_ids"]
        self.rated_mask = self.artifacts["rated_mask"]
        self.movies = self.artifacts["movies"]

        # Create ID-to-index mappings
        self.user_to_index = {
            user_id: idx
            for idx, user_id in enumerate(self.user_ids)
        }

    def recommend(self, user_id, n_recommendations=10):

        # Validate user
        if user_id not in self.user_to_index:
            raise ValueError(f"User ID {user_id} not found")

        user_index = self.user_to_index[user_id]

        # Get predicted ratings
        scores = self.predicted_ratings[user_index].copy()

        # Exclude movies already rated
        rated_indices = self.rated_mask.getrow(user_index).indices
        scores[rated_indices] = -np.inf

        # Select top recommendations
        top_indices = np.argsort(scores)[::-1][:n_recommendations]

        # Build recommendation DataFrame
        recommendations = pd.DataFrame({
            "movieId": [self.movie_ids[i] for i in top_indices],
            "predicted_rating": scores[top_indices]
        })

        # Add movie information
        recommendations = recommendations.merge(
            self.movies,
            on="movieId",
            how="left"
        )

        return recommendations
