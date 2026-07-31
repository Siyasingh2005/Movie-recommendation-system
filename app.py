"""
app.py

Flask web application for the Movie Recommendation System.
Serves a form where the user picks a movie and displays the
top 5 most similar movies based on genre similarity.
"""

from flask import Flask, render_template, request
from recommender import MovieRecommender

app = Flask(__name__)
engine = MovieRecommender("movies.csv")


@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    selected_title = None
    error = None

    if request.method == "POST":
        selected_title = request.form.get("movie_title", "")
        recommendations = engine.recommend(selected_title, top_n=5)
        if not recommendations:
            error = f"No recommendations found for '{selected_title}'."

    return render_template(
        "index.html",
        all_titles=engine.get_all_titles(),
        recommendations=recommendations,
        selected_title=selected_title,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)
