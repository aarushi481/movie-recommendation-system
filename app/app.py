import streamlit as st
import pickle

movies = pickle.load(open("models/movies.pkl", "rb"))
similarity = pickle.load(open("models/similarity.pkl", "rb"))

def recommend(movie):
    movie_index = movies[movies["title"] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies

st.set_page_config(
    page_title="🎬 Movie Recommendation System",
    page_icon="🎥",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.sidebar.title("🎬 Movie Recommender")

st.sidebar.markdown("---")

st.sidebar.success("AI Project")

st.sidebar.write("**Algorithm:**")
st.sidebar.write("Content-Based Filtering")

st.sidebar.write("**Similarity:**")
st.sidebar.write("Cosine Similarity")

st.sidebar.write("**Dataset:**")
st.sidebar.write("TMDB 5000 Movies")

st.sidebar.markdown("---")



st.title("🎬 Movie Recommendation System")

st.markdown(
"""
Discover movies similar to your favorites using an AI-powered
Content-Based Recommendation Engine.
"""
)

st.markdown("---")

selected_movie = st.selectbox(
    "🎥 Select a Movie",
    sorted(movies["title"].values)
)

if st.button("🎬 Recommend Movies"):
    recommendations = recommend(selected_movie)

    st.markdown("## ⭐ Recommended Movies")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations):
        with cols[idx]:
            st.markdown(
                f"""
    ### 🎬

    **{movie}**
    """
            )