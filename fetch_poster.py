import requests

API_KEY = "6dd6c1c03b51b69fe199293d34d873a9"  # your TMDb API key

def fetch_poster(movie_id):
    """Fetch poster image URL for a movie"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"
    response = requests.get(url)
    data = response.json()
    poster_path = data.get('poster_path')
    if poster_path:
        return "https://image.tmdb.org/t/p/w500/" + poster_path
    return "https://via.placeholder.com/500x750.png?text=No+Image"

def fetch_trailer_key(movie_id):
    """Fetch YouTube trailer key for embedding"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}/videos?api_key={API_KEY}&language=en-US"
    response = requests.get(url)
    data = response.json()
    results = data.get("results", [])
    for video in results:
        if video["site"].lower() == "youtube" and video["type"].lower() == "trailer":
            return video["key"]
    return None
