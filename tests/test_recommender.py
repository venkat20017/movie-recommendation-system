from movie_recommendation_system.recommend import MovieRecommender

recommender = MovieRecommender()

results = recommender.recommend(
    user_id=414,
    n_recommendations=10
)

print(results)