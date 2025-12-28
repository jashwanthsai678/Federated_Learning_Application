from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
import random
import numpy as np

from .federated_utils import client_updates, federated_average
from .movies import MOVIES
from .movies import MOVIES
from .genres import GENRES, GENRE_INDEX

GLOBAL_MODEL = None
NUM_MOVIES = 20


# ===============================
# API ENDPOINTS (Federated Learning)
# ===============================

@api_view(['POST'])
def receive_model(request):
    """
    Receives local model weights from a client
    """
    weights = request.data.get("weights")
    if weights:
        client_updates.append(weights)
    return Response({"status": "Model update received"})


@api_view(['GET'])
def send_global_model(request):
    """
    Sends aggregated global model
    """
    global GLOBAL_MODEL

    aggregated = federated_average()
    if aggregated:
        GLOBAL_MODEL = aggregated

    return Response({"global_model": GLOBAL_MODEL})


# ===============================
# WEB UI VIEW (Professor Demo)
# ===============================

def index(request):
    global GLOBAL_MODEL

    recommendation = None
    user_display_data = []
    genre_preferences_display = []

    if request.method == "POST":

        user_ratings = {
            1: 5,   # Inception
            2: 4,   # Interstellar
            3: 5,   # Dark Knight
            5: 1,   # Titanic
            6: 2    # Joker
        }

        user_genre_vector = np.zeros(len(GENRES))

        for movie_id, rating in user_ratings.items():
            movie = MOVIES[movie_id]

            for genre in movie["genres"]:
                user_genre_vector[GENRE_INDEX[genre]] += rating

            user_display_data.append(
                (movie["title"], rating, ", ".join(movie["genres"]))
            )

        user_genre_vector = user_genre_vector / np.linalg.norm(user_genre_vector)

        client_updates.append(user_genre_vector.tolist())

        aggregated = federated_average()
        if aggregated:
            GLOBAL_MODEL = np.array(aggregated)

        best_score = -1
        best_movie = None

        for movie_id, movie in MOVIES.items():
            score = sum(GLOBAL_MODEL[GENRE_INDEX[g]] for g in movie["genres"])
            if score > best_score:
                best_score = score
                best_movie = movie["title"]

        recommendation = best_movie

        for g, v in zip(GENRES, GLOBAL_MODEL):
            genre_preferences_display.append((g, round(v, 3)))

    return render(request, "federated/index.html", {
        "user_data": user_display_data,
        "recommendation": recommendation,
        "genre_preferences": genre_preferences_display
    })
