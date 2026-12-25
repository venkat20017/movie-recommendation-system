import pandas as pd

from movie_recommendation_system.config import DATA_RAW


def load_data():

    links = pd.read_csv(DATA_RAW / "links.csv")
    movies = pd.read_csv(DATA_RAW / "movies.csv")  
    ratings = pd.read_csv(DATA_RAW / "ratings.csv")
    tags = pd.read_csv(DATA_RAW / "tags.csv")

    return links, movies, ratings, tags

