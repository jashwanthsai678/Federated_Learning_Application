import numpy as np

# Store model updates from clients
client_updates = []

def federated_average():
    global client_updates

    if not client_updates:
        return None

    avg_weights = np.mean(client_updates, axis=0)
    client_updates = []  # reset after aggregation

    return avg_weights.tolist()
