import streamlit as st
from recommender import recommend
from fetch_poster import fetch_poster, fetch_trailer_key
import pandas as pd

# Load movie data
movies_df = pd.read_csv("tmdb_5000_movies.csv")
movie_titles = sorted(movies_df["title"].values)

# Streamlit config
st.set_page_config(page_title="🎬 Movie Recommender", layout="wide")

st.title("🎥 Movie Recommender System")
st.markdown("##### Discover movies, posters, and trailers instantly!")

# Sidebar customization
st.sidebar.header("⚙️ Settings")
num_recs = st.sidebar.slider("Number of recommendations", 3, 10, 5)
st.sidebar.info("Use the slider to choose how many similar movies you want.")

# Movie selection
selected_movie = st.selectbox(
    "🎞️ Search or select a movie:",
    options=movie_titles,
    help="Start typing to quickly find your favorite movie!"
)

if st.button("🔍 Show Recommendations"):
    with st.spinner("Finding similar movies... 🎬"):
        recommendations = recommend(selected_movie)

        if not recommendations:
            st.warning("⚠️ Movie not found or no recommendations available.")
        else:
            st.subheader(f"🎯 Movies similar to **{selected_movie}**")

            for title, movie_id in recommendations[:num_recs]:
                poster = fetch_poster(movie_id)
                trailer_key = fetch_trailer_key(movie_id)

                with st.container():
                    col1, col2 = st.columns([1, 2])
                    with col1:
                        st.image(poster, use_container_width=True)
                    with col2:
                        st.markdown(f"### {title}")
                        if trailer_key:
                            st.video(f"https://www.youtube.com/watch?v={trailer_key}")
                        else:
                            st.caption("🎞️ Trailer not available.")
                    st.markdown("---")

# Footer
st.markdown("""
---
👩‍💻 *Built with ❤️ using Streamlit & TMDb API*
""")

# Background and button styling
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
        color: white;
    }
    .stButton>button {
        background-color: #ff4b4b;
        color: white;
        font-weight: bold;
        border-radius: 10px;
    }
    .stButton>button:hover {
        background-color: #ff7878;
    }
    </style>
""", unsafe_allow_html=True)
