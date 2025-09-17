import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster(movie_id):
    requests.get

movies_list = pickle.load(open('movies.pkl', 'rb'))
movies = pd.DataFrame(movies_list)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.set_page_config(page_title="Movie Recommendation System", layout="wide") 
st.title("Movie Recommendation System")
st.write("Welcome to the Movie Recommendation System! Use the sidebar to navigate through different sections.")
st.sidebar.title("Navigation")
st.sidebar.markdown("""
- [Home](#)
- [Recommendations](#)
- [About](#)
""")    
st.sidebar.markdown("Developed by Ayush Shukla")
st.sidebar.markdown("© 2024 Movie Recommendation System")

st.markdown("""
This application provides movie recommendations based on user preferences.  
Use the sidebar to explore different features and functionalities of the system.
""")

st.markdown("### Get Started")
st.markdown("""
1. Navigate to the "Recommendations" section using the sidebar.
2. Input your favorite movies or genres.
3. Receive personalized movie recommendations.
""")

def recommend(movie):
    movie_index = movies[movies['title']==movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),reverse = True,key=lambda x:x[1])[1:6]

    recommendations = []
    for i in movies_list:
        movie_id = i[0]
         
        recommendations.append(movies.iloc[i[0]].title)
    return recommendations
selected_movie = st.selectbox("Select a movie you like:", movies['title'].values)
st.write(f"You selected: {selected_movie}")

if st.button("Get Recommendations"):
    st.write("Here are some movie recommendations based on your selection:")
    reccomendations =  recommend(selected_movie)
    for i in reccomendations:
        st.write(i)