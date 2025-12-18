# 🎬 Movie Recommendation System

A content-based movie recommender that suggests similar films using TF-IDF vectorization and cosine similarity on movie genres. Features both a command-line interface and a modern Flask web application with an intuitive UI for discovering movies.

---

## ✨ Features

- **Content-Based Filtering**: Recommends movies based on genre similarity
- **Dual Interface**: Command-line tool and web application
- **Scalable**: Handles 87,000+ movies with efficient on-demand computation
- **Interactive Web UI**: Beautiful, responsive design with gradient styling
- **Flexible CLI**: Interactive or non-interactive modes with customizable options
- **Memory Efficient**: Computes similarity only for queried movies, not entire dataset

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd movie_recomandation_system
   ```

2. **Create and activate virtual environment** (optional but recommended)
   ```powershell
   # Windows PowerShell
   python -m venv emc
   .\emc\Scripts\Activate.ps1
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Prepare your dataset**
   - Place your `movies.csv` file in the project root or update the path in `app.py` and `movie_recommender.py`
   - CSV should have columns: `movieId`, `title`, `genres`

---

## 💻 Usage

### Web Application (Recommended)

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Open your browser**
   - Navigate to `http://127.0.0.1:5000`
   - Enter a movie title (e.g., "Toy Story (1995)")
   - Click "Get Recommendations"
   - View your personalized recommendations!

3. **Stop the server**
   - Press `CTRL+C` in the terminal

### Command-Line Interface

**Interactive mode:**
```bash
python movie_recommender.py --csv movies.csv
```

**Non-interactive mode:**
```bash
python movie_recommender.py --csv movies.csv --movie "The Matrix (1999)" --top 10
```

**Available options:**
- `--csv`, `-c`: Path to movies CSV file
- `--movie`, `-m`: Movie title (skips interactive prompt)
- `--top`, `-t`: Number of recommendations (default: 5)

---

## 📂 Project Structure

```
movie_recomandation_system/
├── app.py                   # Flask web application
├── movie_recommender.py     # Command-line interface
├── requirements.txt         # Python dependencies
├── sample_movies.csv        # Sample dataset for testing
├── templates/
│   └── index.html          # Web UI template
└── README.md               # This file
```

---

## 🛠️ Technical Details

### Algorithm
- **TF-IDF Vectorization**: Converts movie genres into numerical vectors
- **Cosine Similarity**: Measures similarity between genre vectors
- **On-Demand Computation**: Calculates similarities only when needed (memory efficient)

### Tech Stack
- **Backend**: Python 3.11, Flask
- **ML Libraries**: scikit-learn, pandas
- **Frontend**: HTML5, CSS3 (no external frameworks)

---

## 📊 Example Output

```
Enter a movie name: Toy Story (1995)

🎬 Recommended Movies:

- Jumanji (1995)
- Grumpier Old Men (1995)
- Father of the Bride Part II (1995)
- Waiting to Exhale (1995)
- Sabrina (1995)
```

---

## 🔄 Updating the Dataset

If you modify your `movies.csv` file:

1. Stop the Flask server (if running)
2. Restart it:
   ```bash
   python app.py
   ```

The application will automatically reload the updated data.

---

## 🐛 Troubleshooting

**Issue**: "Movie not found"
- Ensure the exact movie title matches the CSV (including year in parentheses)
- Check that the CSV file loaded correctly (check terminal output)

**Issue**: Server won't start
- Check if port 5000 is already in use
- Try stopping Python processes: `taskkill /F /IM python.exe` (Windows)

**Issue**: Memory errors with large datasets
- The app is optimized for large datasets (87K+ movies)
- If issues persist, consider reducing dataset size or increasing system RAM

---

## 🚀 Future Enhancements

- [ ] Fuzzy title matching for partial searches
- [ ] Multiple recommendation algorithms (collaborative filtering)
- [ ] User ratings integration
- [ ] Movie posters and metadata display
- [ ] Search history and favorites
- [ ] Docker containerization
- [ ] REST API endpoints
- [ ] Unit tests and CI/CD pipeline

---

## 📄 License

This project is open source and available for educational purposes.

---

## 👤 Author

Created as a machine learning demonstration project.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

---

**Enjoy discovering new movies! 🍿🎥**

