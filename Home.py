import streamlit as st
import requests

URL = "http://127.0.0.1:8000/recommender"

st.set_page_config(
    page_title="movie recommender",
)
st.title("Movie Recommender System")

movie = st.text_input("Enter Movie Name ")

button = st.button("Search")

if button:
    if movie.strip() == "" or len(movie) == 0:
        st.warning("Please enter a valid movie name")

    else:
        response = requests.get(URL, params={"movie_name": movie})

        if response.status_code == 200:
            data = response.json()
            st.success("Recommended Movies: ")

            for i, name in enumerate(data):
                st.write(f"{i + 1}: {name}")

        else:
            st.error("Something went wrong")
