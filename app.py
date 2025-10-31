import streamlit as st
import pickle
import pandas as pd
import requests

import gdown
import os

def load_similarity():
    if not os.path.exists("similarity.pkl"):
        url = "https://drive.google.com/uc?id=1RR5UauodngmFWVpvaXm4IjBv0Pi6KTOW"  # direct link
        gdown.download(url, "similarity.pkl", quiet=False)
    with open("similarity.pkl", "rb") as f:
        return pickle.load(f)


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=c22648af6bb2b11d7bf593bba10e8a2a&language=en-US"
    response = requests.get(url)
    data = response.json()
    return "https://image.tmdb.org/t/p/w500" + data['poster_path']



def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters



movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = load_similarity()


st.set_page_config(page_title="🎬 Movie Recommender", page_icon="🎥", layout="wide")


st.markdown("""
<style>
body {
    background-color: #0f0f0f;
    color: #f8f9fa;
    font-family: 'Poppins', sans-serif;
}
h1, h3 {
    text-align: center;
    color: #E50914;
}
.stSelectbox label {
    font-size: 18px;
    font-weight: bold;
    color: #f8f9fa;
}
button {
    background-color: #E50914 !important;
    color: white !important;
    font-weight: bold !important;
    border-radius: 8px !important;
}
.movie-card {
    position: relative;
    border-radius: 15px;
    overflow: hidden;
    transition: transform 0.4s ease, box-shadow 0.4s ease;
    box-shadow: 0 4px 15px rgba(0,0,0,0.5);
}
.movie-card:hover {
    transform: scale(1.05);
    box-shadow: 0 0 25px rgba(229, 9, 20, 0.8);
}
.movie-poster {
    width: 100%;
    height: 350px;
    object-fit: cover;
}
.movie-overlay {
    position: absolute;
    bottom: 0;
    width: 100%;
    padding: 12px;
    background: linear-gradient(180deg, rgba(0,0,0,0) 0%, rgba(15,15,15,0.95) 100%);
    text-align: center;
}
.movie-title {
    color: #fff;
    font-size: 16px;
    font-weight: 600;
}
.footer {
    text-align: center;
    color: #aaa;
    margin-top: 40px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


st.title("🎥 Movie Recommender System")
st.write("✨ Discover 5 movies similar to your favorite one!")

selected_movie_name = st.selectbox("🎬 Select a Movie", movies['title'].values)

if st.button("🔎 Show Recommendations"):
    names, posters = recommend(selected_movie_name)
    cols = st.columns(5)

    for idx, col in enumerate(cols):
        with col:
            st.markdown(f"""
                <div class="movie-card">
                    <img src="{posters[idx]}" class="movie-poster" alt="Movie Poster">
                    <div class="movie-overlay">
                        <div class="movie-title">{names[idx]}</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

st.markdown('<div class="footer">🎬 Built By Aman Pawar</div>', unsafe_allow_html=True)
