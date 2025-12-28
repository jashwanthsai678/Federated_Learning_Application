
# 🎬 Federated Movie Recommendation System  
### Privacy-Preserving Netflix-Style Recommender using Federated Learning

---

## 📌 Overview

Traditional recommendation systems (Netflix, Amazon Prime) rely on centralized user data, which raises privacy concerns.
This project implements a **Federated Learning–based Movie Recommendation System** where **user data never leaves the client device**.

Only learned model parameters are shared with the server, ensuring **strong data privacy** while still providing accurate recommendations.

---

## 🧠 Key Idea

Each user:
- Rates movies locally
- Learns genre preferences on their own device
- Shares only model updates (not raw data)

The server:
- Aggregates model updates using Federated Averaging (FedAvg)
- Sends the global model back to clients

---

## 🏗️ Architecture

Client → Local Training → Model Weights → Server  
Server → Federated Aggregation → Global Model → Client

🚫 No ratings or personal data are stored centrally.

---

## 🎯 Features

- Federated Learning (FedAvg)
- Genre-aware recommendations
- Content-based filtering
- Privacy-preserving design
- Explainable recommendations
- Web-based UI using Django

---

## 🎥 Movie & Genre Data

Movies are associated with genres such as:
- Action
- Sci-Fi
- Drama
- Romance
- Crime
- Fantasy

Ratings are used to learn user genre preferences mathematically.

---

## 🔐 Privacy Guarantee

| Data Type | Shared |
|---------|--------|
User Identity | ❌ No  
Movie History | ❌ No  
Ratings | ❌ No  
Model Weights | ✅ Yes  

---

## 🧪 Technologies Used

- Python 3.10+
- Django & Django REST Framework
- NumPy
- Federated Learning (Custom Implementation)
- HTML & CSS

---

## 📁 Project Structure

```
federated_movie_recommender/
│
├── server/
│   ├── manage.py
│   └── federated/
│       ├── views.py
│       ├── federated_utils.py
│       ├── movies.py
│       ├── templates/
│
├── client/
│   ├── client.py
│   ├── local_model.py
│
└── README.md
```

---

## ▶️ Running the Project

### 1. Install Dependencies
```
pip install django djangorestframework numpy requests
```

### 2. Run Server
```
cd server
python manage.py runserver
```

### 3. Open Browser
```
http://127.0.0.1:8000/federated/
```

```

---

## 🧑‍🏫 Academic Value

- Federated Learning
- Privacy-Preserving AI
- Recommendation Systems
- Distributed ML
- Explainable AI

---

## 🚀 Future Enhancements

- Differential Privacy
- Secure Aggregation
- Matrix Factorization
- Cloud Deployment

---

## 📜 License

Educational and research use only.
