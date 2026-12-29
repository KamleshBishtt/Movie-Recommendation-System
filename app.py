import pandas as pd
import difflib
import streamlit as st

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)


# CUSTOM CSS
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}
h1 {
    color: white;
    text-align: center;
    font-size: 42px;
}
.subtitle {
    text-align: center;
    color: #B0B0B0;
    font-size: 18px;
    margin-bottom: 35px;
}
.stButton button {
    background-color: #E50914;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
    width: 100%;
}
.stButton button:hover {
    background-color: #B20710;
    color: white;
}
.movie-card {
    background-color: #1C1F26;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 20px;
    min-height: 115px;
    border: 1px solid #333333;
}
.movie-title {
    color: white;
    font-size: 17px;
    font-weight: bold;
}
.movie-number {
    color: #E50914;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# LOAD DATASET AND BUILD RECOMMENDATION MODEL
@st.cache_resource
def load_movie_data():
    df = pd.read_csv("movies.csv")

    selected_features = [
        "genres",
        "keywords",
        "tagline",
        "cast",
        "director"
    ]

    for feature in selected_features:
        df[feature] = df[feature].fillna("")

    combined_features = (
        df["genres"] + " " +
        df["keywords"] + " " +
        df["tagline"] + " " +
        df["cast"] + " " +
        df["director"]
    )

    vectorizer = TfidfVectorizer()
    feature_vectors = vectorizer.fit_transform(combined_features)
    similarity = cosine_similarity(feature_vectors)
    list_of_all_titles = df["title"].tolist()

    return df, similarity, list_of_all_titles


df, similarity, list_of_all_titles = load_movie_data()


# RECOMMENDATION FUNCTION
def recommend_movies(movie_name):
    close_match = difflib.get_close_matches(
        movie_name,
        list_of_all_titles
    )

    if not close_match:
        return None, []

    matched_movie = close_match[0]
    index_of_the_movie = df.index[df["title"] == matched_movie][0]

    similarity_score = list(
        enumerate(similarity[index_of_the_movie])
    )

    sorted_similar_movies = sorted(
        similarity_score,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for movie in sorted_similar_movies[1:31]:
        recommendations.append(
            df.iloc[movie[0]]["title"]
        )

    return matched_movie, recommendations


# STREAMLIT APPLICATION INTERFACE
st.title("🎬 Movie Recommendation System")

st.markdown(
    '<p class="subtitle">Discover movies similar to your favourite movies!</p>',
    unsafe_allow_html=True
)

movie_name = st.text_input(
    "Enter your favourite movie name:",
    placeholder="Example: Avatar, Iron Man, Titanic"
)

if st.button("Get Recommendations"):
    if movie_name.strip():
        matched_movie, recommendations = recommend_movies(
            movie_name.strip()
        )

        if matched_movie:
            st.success(
                f"Showing recommendations for: {matched_movie}"
            )
            st.subheader("Recommended Movies")

            for i in range(0, len(recommendations), 3):
                cols = st.columns(3)

                for j, col in enumerate(cols):
                    if i + j < len(recommendations):
                        with col:
                            movie = recommendations[i + j]
                            st.markdown(
                                f"""
                                <div class="movie-card">
                                    <div class="movie-number">
                                        RECOMMENDATION #{i + j + 1}
                                    </div>
                                    <div class="movie-title">
                                        {movie}
                                    </div>
                                </div>
                                """,
                                unsafe_allow_html=True
                            )
        else:
            st.error("Movie not found in the dataset.")
    else:
        st.warning("Please enter a movie name.")


# FOOTER
st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#777;'>"
    "Movie Recommendation System | Built with Python & Streamlit"
    "</p>",
    unsafe_allow_html=True
)

