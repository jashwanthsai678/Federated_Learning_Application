import json
import sys
import requests
from local_model import LocalRecommender

SERVER_URL = "http://127.0.0.1:8000/federated"

def load_user_data(filename):
    with open(filename) as f:
        return json.load(f)["movies"]

def main():
    if len(sys.argv) < 2:
        print("Usage: python client.py user_data_X.json")
        return

    filename = sys.argv[1]
    print(f"🚀 Client started with {filename}")

    user_data = load_user_data(filename)

    model = LocalRecommender()
    model.train(user_data)

    weights = model.get_weights()
    requests.post(f"{SERVER_URL}/upload/", json={"weights": weights})
    print("✅ Sent local model update")

    response = requests.get(f"{SERVER_URL}/global/")
    global_model = response.json().get("global_model")

    model.load_global_weights(global_model)
    print(f"🎯 Recommended Movie: {model.recommend()}")

if __name__ == "__main__":
    main()
