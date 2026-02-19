# AI + React Screening Project

A full-stack web application built using **Flask (Backend)** and **React (Frontend)** with integrated **Machine Learning sentiment analysis**.

This project allows users to submit feedback and automatically detects the emotion of the feedback using a trained ML model. Admins can view analytics and dashboard summaries.

---

## 🚀 Tech Stack

### Backend
- Flask
- Flask-SQLAlchemy
- SQLite
- Scikit-learn (TF-IDF + Logistic Regression)
- Pandas

### Frontend
- React
- React Router

---

## 🔐 Features

### 👤 User
- Sign Up
- Login
- Submit Feedback (Rating + Comment)
- Automatic Emotion Prediction (AI-based)

### 👑 Admin
- Static Admin Login (`admin / admin123`)
- View All Feedback
- View Emotion Distribution
- View Average Rating
- Pagination with Page Size Selection

---

## 🤖 AI Model

- Dataset: `EmotionDetection.csv`
- Model: TF-IDF Vectorizer + Logistic Regression
- Emotion predicted based on textual feedback
- Emotion stored in database

---

## 📂 Project Structure

```
ai-react-screening/
│
├── backend/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── ml/
│   ├── app.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── README.md
```

---

## ⚙️ How To Run The Project

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-react-screening.git
cd ai-react-screening
```

---

## 🔧 Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
python app.py
```

Backend runs at:

```
http://127.0.0.1:5000
```

---

## 💻 Frontend Setup

Open a new terminal:

```bash
cd frontend
npm install
npm start
```

Frontend runs at:

```
http://localhost:3000
```

---

## 🔑 Login Credentials

### Admin
```
Email: admin
Password: admin123
```

### User
Create an account using the Signup page.

---

## 📊 Dashboard Features

- Total Users
- Total Feedback Count
- Average Rating
- Emotion Distribution
- Paginated Feedback List

---

## 🧠 Design Highlights

- Layered Backend Architecture
- Clean REST API Design
- Role-Based Routing
- Machine Learning Integration
- Pagination & Page Size Control
- Modern UI with Gradient Theme

---

## 📌 Notes

- SQLite database is created automatically on first run.
- Emotion model loads and trains at server startup.

---


