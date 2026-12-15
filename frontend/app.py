
import streamlit as st
import requests

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CineMatch | Movie Recommendations",
    page_icon="🎬",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #101014;
    color: #F5F5F5;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero-title {
    font-size: 42px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.hero-subtitle {
    color: #A1A1AA;
    font-size: 16px;
    margin-top: 8px;
    margin-bottom: 30px;
}

.section-heading {
    font-size: 24px;
    font-weight: 700;
    margin-top: 25px;
    margin-bottom: 15px;
}

.stButton > button {
    background-color: #E50914;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 700;
    min-height: 43px;
}

.stButton > button:hover {
    background-color: #B80710;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #202027;
    border: 1px solid #34343D;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: white;
}

[data-testid="stMetricLabel"] {
    color: #A1A1AA;
}

hr {
    border-color: #34343D;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HERO SECTION
# ==========================================

st.markdown(
    '<div class="hero-title">🎬 CineMatch</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-subtitle">'
    'Discover your next favourite movie. '
    'Personalized recommendations powered by Machine Learning.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 4. USER INPUT
# ==========================================

st.markdown(
    '<div class="section-heading">Find Your Recommendations</div>',
    unsafe_allow_html=True
)

with st.container(border=True):

    with st.form("recommendation_form"):

        col1, col2 = st.columns(2)

        with col1:
            user_id = st.number_input(
                "Enter User ID",
                min_value=1,
                max_value=610,
                value=414,
                step=1
            )

        with col2:
            n_recommendations = st.slider(
                "Number of recommendations",
                min_value=5,
                max_value=20,
                value=10
            )

        submitted = st.form_submit_button(
            "✨ Get My Recommendations",
            use_container_width=True
        )


# ==========================================
# 5. FETCH RECOMMENDATIONS FROM FASTAPI
# ==========================================

if submitted:

    try:
        with st.spinner("Finding movies you'll love..."):

            response = requests.get(
                f"{API_URL}/recommend/{user_id}",
                params={"n": n_recommendations},
                timeout=15
            )

            if response.status_code == 200:

                data = response.json()

                st.session_state["recommendations"] = (
                    data["recommendations"]
                )

                st.session_state["selected_user"] = user_id

            else:

                st.session_state.pop("recommendations", None)

                error_message = response.json().get(
                    "detail",
                    "Unable to fetch recommendations."
                )

                st.error(error_message)

    except requests.exceptions.ConnectionError:

        st.error(
            "Cannot connect to FastAPI. "
            "Please start the backend server."
        )

    except requests.exceptions.RequestException as error:

        st.error(f"API request failed: {error}")


# ==========================================
# 6. DISPLAY RECOMMENDATIONS
# ==========================================

if "recommendations" in st.session_state:

    recommendations = st.session_state["recommendations"]

    selected_user = st.session_state["selected_user"]

    if recommendations:

        # Calculate average predicted rating
        average_rating = sum(
            float(movie["predicted_rating"])
            for movie in recommendations
        ) / len(recommendations)

        st.markdown("---")

        st.markdown(
            f'<div class="section-heading">'
            f'Your Recommendations · User {selected_user}'
            f'</div>',
            unsafe_allow_html=True
        )

        # Summary metrics
        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Movies Recommended",
            len(recommendations)
        )

        metric2.metric(
            "Average Predicted Rating",
            f"{average_rating:.2f} / 5"
        )

        metric3.metric(
            "Recommendation Algorithm",
            "Truncated SVD"
        )

        st.markdown("---")

        # ----------------------------------
        # MOVIE CARDS
        # ----------------------------------

        for i in range(0, len(recommendations), 2):

            col1, col2 = st.columns(2)

            for column, movie_index in zip(
                [col1, col2],
                range(i, min(i + 2, len(recommendations)))
            ):

                movie = recommendations[movie_index]

                title = str(movie["title"])
                genres = str(movie["genres"])
                rating = float(movie["predicted_rating"])

                with column:

                    with st.container(border=True):

                        st.caption(
                            f"RECOMMENDATION #{movie_index + 1}"
                        )

                        st.subheader(title)

                        # Genre display
                        genre_list = genres.split("|")

                        st.caption(
                            "  ·  ".join(genre_list)
                        )

                        # Predicted rating
                        st.markdown(
                            f"⭐ **{rating:.2f} / 5.00**"
                        )

                        # Rating progress bar
                        st.progress(
                            max(0.0, min(1.0, rating / 5))
                        )

    else:

        st.info("No recommendations found for this user.")


# ==========================================
# 7. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#71717A;">
        <b>CineMatch</b>
        <br>
        Movie recommendations powered by Truncated SVD
        <br>
        Built with Python · FastAPI · Streamlit
    </div>
    """,
    unsafe_allow_html=True
)
