import numpy as np

class LocalRecommender:
    def __init__(self, num_movies=5):
        self.num_movies = num_movies
        self.weights = np.random.rand(num_movies)

    def train(self, user_ratings):
        """
        Simple training:
        Weight = rating influence
        """
        for movie in user_ratings:
            idx = movie["id"] - 1
            self.weights[idx] += movie["rating"] * 0.1

    def get_weights(self):
        return self.weights.tolist()

    def load_global_weights(self, global_weights):
        if global_weights:
            self.weights = np.array(global_weights)

    def recommend(self):
        """
        Recommend top movie locally
        """
        return np.argmax(self.weights) + 1
