# 🎬 CineMatch — Movie Recommendation System

**Discover movies you'll love with Machine Learning.**

CineMatch is an end-to-end Movie Recommendation System built using Python, Machine Learning, FastAPI, and Streamlit. It explores multiple recommendation techniques and uses **Truncated SVD (Matrix Factorization)** as its primary recommendation model.

The project is built using the MovieLens dataset and aims to deliver personalized movie recommendations based on users' historical ratings.

---

## ✨ Features

- 🎯 Personalized movie recommendations based on user preferences.
- 🤝 User-Based Collaborative Filtering.
- 🎥 Item-Based Collaborative Filtering.
- 🧠 Content-Based Filtering using TF-IDF.
- ⚡ Matrix Factorization using Truncated SVD.
- 📊 Model evaluation using Precision@K, Recall@K, and NDCG@K.
- 🚀 FastAPI backend for serving recommendations.
- 🎨 Streamlit frontend for interactive recommendations.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Recommendation Algorithms | Collaborative Filtering, TF-IDF, SVD |
| Similarity | Cosine Similarity |
| Backend | FastAPI |
| Frontend | Streamlit |
| Model Persistence | Joblib |
| Package Management | uv |
| Version Control | Git, GitHub |

## 📂 Dataset

**MovieLens Latest Small Dataset**

- 100,836 user ratings
- 9,742 movies
- 610 users
- 3,683 tags

The dataset contains movie information, user ratings, genres, and tags.

## 🧠 Recommendation Algorithms

I implemented and explored four recommendation approaches:

1. **User-Based Collaborative Filtering:** Finds users with similar rating patterns and recommends movies they liked.

2. **Item-Based Collaborative Filtering:** Identifies movies with similar user-rating patterns.

3. **Content-Based Filtering:** Uses movie genres and tags with TF-IDF and cosine similarity to recommend similar movies.

4. **Matrix Factorization (Truncated SVD):** Learns latent user and movie representations to predict ratings for unseen movies.

### 🏆 Model Evaluation

The models were evaluated using ranking metrics with K = 10 and a relevance threshold of 4.0 stars.

| Metric | Truncated SVD |
|---|---:|
| Precision@10 | 0.1217 |
| Recall@10 | 0.1148 |
| NDCG@10 | 0.1696 |

**Truncated SVD was selected as the primary recommendation model** based on its performance in the experiments.

## 🏗️ Project Architecture

```text
movie-recommendation-system/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── 01_data_understanding.ipynb
│
├── src/
│   └── movie_recommendation_system/
│       ├── __init__.py
│       └── recommend.py
│
├── models/
│   └── svd_recommender.joblib
│
├── api/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   └── test_recommender.py
│
├── pyproject.toml
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd movie-recommendation-system
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Start the FastAPI backend

```bash
uv run uvicorn api.main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### 4. Start the Streamlit frontend

Open another terminal:

```bash
uv run streamlit run frontend/app.py
```

Open the application:

`http://localhost:8501`

## 🔮 Future Improvements

- Handle the cold-start problem for new users.
- Implement popularity-based recommendations.
- Add genre-based onboarding for new users.
- Integrate movie posters and cinematic backdrops.
- Explore hybrid recommendation techniques.
- Add automated testing with Pytest.
- Dockerize the application.
- Deploy the application.

## 🎯 Project Goal

The goal of CineMatch is to understand how recommendation systems work in practice — from data exploration and model development to evaluation, API development, and frontend integration.

---

**Built with ❤️ using Python, Machine Learning, FastAPI, and Streamlit.**