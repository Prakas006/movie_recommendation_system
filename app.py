import os
from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Global variables to store data and TF-IDF vectorizer
movies = None
tfidf_vectorizer = None
tfidf_matrix = None

def load_data(csv_path):
    """Load movies CSV and prepare TF-IDF matrix (but don't compute full similarity)."""
    global movies, tfidf_vectorizer, tfidf_matrix
    
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"CSV file not found at {csv_path}")
    
    movies = pd.read_csv(csv_path)
    movies['genres'] = movies.get('genres', '').fillna('')
    
    # TF-IDF vectorization only (don't compute full similarity matrix to save memory)
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf_vectorizer.fit_transform(movies['genres'])

def recommend(movie_title, top_n=5):
    """Return a list of recommended movie titles, or None if the movie wasn't found."""
    if not isinstance(movie_title, str) or movie_title.strip() == '':
        return None
    
    matches = movies[movies['title'].str.lower() == movie_title.lower()]
    if matches.empty:
        return None
    
    idx = matches.index[0]
    
    # Compute similarity only for this specific movie (memory efficient)
    movie_vector = tfidf_matrix[idx]
    similarities = cosine_similarity(movie_vector, tfidf_matrix).flatten()
    
    # Get top N similar movies (excluding the movie itself)
    sim_scores = list(enumerate(similarities))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top_movies = [movies.iloc[i[0]].title for i in sim_scores[1: top_n + 1]]
    return top_movies

@app.route('/', methods=['GET', 'POST'])
def index():
    recommendations = None
    error = None
    movie_name = ''
    
    if request.method == 'POST':
        movie_name = request.form.get('movie_name', '').strip()
        if movie_name:
            recs = recommend(movie_name, top_n=5)
            if recs:
                recommendations = recs
            else:
                error = f"Movie '{movie_name}' not found. Please try another title."
        else:
            error = "Please enter a movie name."
    
    return render_template('index.html', 
                         recommendations=recommendations, 
                         error=error, 
                         movie_name=movie_name)

if __name__ == '__main__':
    # Load data on startup - prioritize the full dataset
    csv_path = r'C:/Users/chinm/Downloads/ml-32m/ml-32m/movies.csv'
    
    # Fallback to sample if full dataset doesn't exist
    if not os.path.exists(csv_path):
        csv_path = os.path.join(os.path.dirname(__file__), 'sample_movies.csv')
    
    print(f"Loading data from {csv_path}...")
    load_data(csv_path)
    print(f"Loaded {len(movies)} movies. Starting web server...")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
