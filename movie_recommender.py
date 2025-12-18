import sys
import os
import argparse
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def load_data_and_similarity(csv_path):
    """Load movies CSV, prepare TF-IDF on genres and return (movies_df, similarity_matrix).

    Raises SystemExit with a helpful message if the file is missing or can't be read.
    """
    if not os.path.exists(csv_path):
        sys.exit(f"ERROR: movies CSV not found at {csv_path}. Please download the dataset or update the path.")

    try:
        movies = pd.read_csv(csv_path)
    except Exception as e:
        sys.exit(f"ERROR: failed to read CSV at {csv_path}: {e}")

    # Clean data
    movies['genres'] = movies.get('genres', '').fillna('')

    # TF-IDF and similarity
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(movies['genres'])
    similarity = cosine_similarity(tfidf_matrix)

    return movies, similarity


def recommend(movie_title, movies, similarity, top_n=5):
    """Return a list of recommended movie titles, or None if the movie wasn't found."""
    if not isinstance(movie_title, str) or movie_title.strip() == '':
        return None

    matches = movies[movies['title'].str.lower() == movie_title.lower()]
    if matches.empty:
        return None

    idx = matches.index[0]
    sim_scores = list(enumerate(similarity[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top_movies = [movies.iloc[i[0]].title for i in sim_scores[1: top_n + 1]]
    return top_movies


def parse_args(argv=None):
    p = argparse.ArgumentParser(description='Simple movie recommender based on genres TF-IDF cosine similarity')
    p.add_argument('--csv', '-c', default=r'C:\Users\chinm\Desktop\movie_recomandation_system\movies.csv',
                   help='Path to movies.csv (default: %(default)s)')
    p.add_argument('--top', '-t', type=int, default=5, help='Number of recommendations to show')
    p.add_argument('--movie', '-m', type=str, default=None, help='Movie title to get recommendations for (non-interactive)')
    return p.parse_args(argv)


if __name__ == '__main__':
    args = parse_args()
    movies, similarity = load_data_and_similarity(args.csv)

    # Use movie from CLI if provided, otherwise ask interactively
    if args.movie:
        movie_name = args.movie
    else:
        movie_name = input("Enter a movie name: ")
    recs = recommend(movie_name, movies, similarity, top_n=args.top)

    print("\n🎬 Recommended Movies:\n")
    if not recs:
        print("❌ Movie not found. Try another name.")
    else:
        for m in recs:
            print("-", m)
