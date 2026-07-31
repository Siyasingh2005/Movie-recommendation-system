# 🎬 Movie Recommendation System

**Name:** SIYA SINGH
**Registration Number:** 23MIP10030
**Application Number:** IN26011506
**Batch Number:** 1A
**Email ID:** siya.23mip10030@vitbhopal.ac.in

A web-based Movie Recommendation System built using Python, Flask, Pandas, and Scikit-learn. The application recommends similar movies based on genre similarity using TF-IDF Vectorization and Cosine Similarity.

## 📌 Project Overview

The Movie Recommendation System helps users discover movies similar to their selected movie. It uses a content-based recommendation approach by analyzing movie genres and calculating similarity scores between movies. The project features a simple web interface built with Flask and can be deployed online using Render.

## 🚀 Features

- Movie recommendation based on content (genre) similarity
- User-friendly web interface (dropdown selection)
- Fast recommendation generation — similarity matrix is precomputed once at startup
- Content-Based Filtering
- Flask web application
- Ready for deployment on Render

## 🛠️ Tech Stack

- Python 3
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML5
- CSS3
- Gunicorn
- Render

## 📂 Project Structure

```
Movie-Recommendation-System/
│── app.py
│── recommender.py
│── movies.csv
│── requirements.txt
│── Procfile
│── README.md
│── templates/
│     └── index.html
│── static/
│     └── style.css
```

## ⚙️ Installation

Navigate to the project folder:
```bash
cd Movie-Recommendation-System
```

Create a virtual environment:
```bash
python -m venv venv
```

Activate the virtual environment.

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

Install the required packages:
```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

Start the Flask server:
```bash
python app.py
```

Open your browser and visit:
```
http://127.0.0.1:5000
```

## 🧠 Recommendation Algorithm

This project uses Content-Based Filtering.

Workflow:
1. Load the movie dataset (`movies.csv`).
2. Extract movie genres and clean the pipe-separated format.
3. Convert genres into TF-IDF vectors using `TfidfVectorizer`.
4. Compute cosine similarity between every pair of movies (precomputed once at app startup for speed).
5. When a user selects a movie, look up its row in the similarity matrix and return the top 5 most similar movies (excluding the movie itself).

## 📊 Dataset

This project ships with a small built-in sample dataset (`movies.csv`, 50 movies) containing:
- Movie titles
- Genres

The dataset structure follows the same format as the MovieLens Latest Small Dataset from GroupLens Research, so it can easily be swapped for the full dataset by replacing `movies.csv` with a MovieLens `movies.csv` file (same three columns: `movieId`, `title`, `genres`).

## 🌐 Deployment

This application can be deployed on Render using:

- **Build Command:**
```bash
pip install -r requirements.txt
```

- **Start Command:**
```bash
gunicorn app:app
```

## 📈 Future Improvements

- Movie posters
- Search autocomplete
- TMDb API integration
- User authentication
- Personalized recommendations
- Rating prediction
- Full MovieLens dataset integration
- Dark mode toggle

## 📄 License

This project is developed for educational and learning purposes.
