
from fastapi import FastAPI, HTTPException
from movie_recommendation_system.recommend import MovieRecommender

app = FastAPI(
    title="Movie Recommendation API",
    description="An API that recommends movies using collaborative filtering and SVD.",
    version="1.0.0"
)

# Load the trained recommender once when the API starts
recommender = MovieRecommender()


@app.get("/")
def home():
    return {
        "message": "Movie Recommendation API is running!"
    }


@app.get("/recommend/{user_id}")
def get_recommendations(user_id: int, n: int = 10):
    try:
        recommendations = recommender.recommend(
            user_id=user_id,
            n_recommendations=n
        )

        return {
            "user_id": user_id,
            "recommendations": recommendations.to_dict(orient="records")
        }

    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error))
