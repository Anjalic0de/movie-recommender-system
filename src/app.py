import os
import streamlit as st
import pickle
import pandas as pd

def recommend(movie):
    if similarity is None:
        return ["Demo mode: No recommendations available"]

    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies


# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(BASE_DIR, '..', 'data')

# Safe loading
try:
    movies_dict = pickle.load(open(os.path.join(data_path, 'movie_dict.pkl'), 'rb'))
    similarity = pickle.load(open(os.path.join(data_path, 'similarity.pkl'), 'rb'))
    movies = pd.DataFrame(movies_dict)
except:
    st.warning("Running in demo mode (data files not available).")
    movies = pd.DataFrame({'title': ['Sample Movie 1', 'Sample Movie 2']})
    similarity = None


# UI
st.title("Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a movie",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)
    for i in recommendations:
        st.write(i)