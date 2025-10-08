import streamlit as st
import pickle
import requests
from PIL import Image
from io import BytesIO

# ---------------- Load Data ----------------
movies = pickle.load(open(r"C:\Users\sivar\OneDrive\Desktop\ml\mlproject1\movie_list.pkl", "rb"))
similarity = pickle.load(open(r"C:\Users\sivar\OneDrive\Desktop\ml\mlproject1\similarity.pkl", "rb"))

# ---------------- Recommend Function ----------------
def recommend(movie_name):
    movie_name = movie_name.lower()
    matches = movies[movies['title'].str.lower() == movie_name]
    
    if matches.empty:
        return [], []
    
    index = matches.index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    
    recommended_movies = []
    recommended_posters = []
    for i in distances[1:11]:  # top 10 recommendations
        recommended_movies.append(movies.iloc[i[0]]['title'])
        recommended_posters.append(movies.iloc[i[0]]['poster_url'] if 'poster_url' in movies.columns else "")
    
    return recommended_movies, recommended_posters

# ---------------- Streamlit Layout ----------------
st.set_page_config(page_title="Movie Recommender", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    /* Change the background color */
    .stApp {
        background-color: white;  /* Dark blue/black background */
        color: red;
    }

    /* Header colors */
    h1, h4 {
        color: #FF4B4B;  /* Keep header red */
    }

    /* Input box style */
    .stTextInput>div>div>input {
        background-color: #1f1f1f;
        color: white;
    }

    /* Button style */
    .stButton>button {
        background-color: #FF4B4B;
        color: white;
        height: 3em;
        font-size:16px;
    }

    /* Poster hover effect */
    .poster:hover {
        transform: scale(1.05);
        transition: transform 0.3s;
    }
    </style>
""", unsafe_allow_html=True)


# Header
st.markdown("<h1 style='text-align:center;'>🎬 Movie Recommendation System</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align:center; color:gray;'>Discover your next favorite movie!</h4>", unsafe_allow_html=True)
st.write("---")

# Input
movie_input = st.text_input("Type your favorite movie:")

# Recommend Button
if st.button("Recommend"):
    if movie_input:
        names, posters = recommend(movie_input)
        if names:
            st.markdown("### Top Recommendations")
            # Display in rows of 5
            for i in range(0, len(names), 5):
                cols = st.columns(5)
                for col, name, poster in zip(cols, names[i:i+5], posters[i:i+5]):
                    col.markdown(f"<h5 style='text-align:center'>{name}</h5>", unsafe_allow_html=True)
                    try:
                        if poster:
                            response = requests.get(poster)
                            img = Image.open(BytesIO(response.content))
                            col.image(img, use_column_width=True, output_format="PNG", caption=name)
                        else:
                            col.write("No Image")
                    except:
                        col.write("No Image")
        else:
            st.warning("❌ Movie not found! Check spelling or try another.")
    else:
        st.warning("Please type a movie name first!")

# Footer
st.markdown("<p style='text-align:center; color:gray;'>Made with ❤️ by Siva Rama Krishna</p>", unsafe_allow_html=True)
