# 🩺 SymptoTrack AI

A futuristic, intelligent symptom-tracking and disease prediction web application built with Django and scikit-learn.

![SymptoTrack AI](https://img.shields.io/badge/SymptoTrack-AI-blue?style=for-the-badge)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.14+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)

## ✨ Overview

**SymptoTrack AI** is a lightweight, responsive web application that leverages machine learning to match user-reported symptoms with potential diseases. Unlike basic keyword matchers, our system:
- 🧠 **Understands Context**: Uses NLP and TF-IDF vectorization to map symptom descriptions to conditions.
- 🛡️ **Validates Input**: Rejects unrelated text (e.g., "hello", "what is the weather") and specifically asks for valid symptoms.
- 💾 **Tracks History**: Saves successful predictions to a secure SQLite database for personal logging.
- 🎨 **Modern Interface**: Provides a sleek, user-friendly chat interface for diagnosing symptoms.

## 🚀 Features

- **Intelligent Symptom Matching**: Trained on a medical dataset (`Symptom2Disease.csv`) using Cosine Similarity.
- **Smart Retraining**: Automatically retrains the model if the dataset changes.
- **User Authentication**: Secure Login & Registration system to keep track of individual health histories.
- **Chatbot UI**: Interactive, conversational interface for an engaging user experience.
- **Practice Mode**: Includes a Python For-loop practice environment for beginners (Bonus Feature!).

## 📁 Project Structure

```text
Symptotrack AI/
├── chatbot/                 # Main Django App (Views, Models, URLs)
├── Dataset/                 # Contains Symptom2Disease.csv
├── model/                   # Stores the generated ML model (.pkl)
├── symptotrack_project/     # Django Project Settings & Configuration
├── templates/chatbot/       # HTML Templates for UI
├── db.sqlite3               # SQLite Database
├── requirements.txt         # Project Dependencies
├── manage.py                # Django Management Script
└── README.md                # Project Documentation
```

## 🛠️ Installation & Setup

Follow these steps to run the application locally on your machine.

### Prerequisites
- **Python 3.14+** is required.

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd "Symptotrack AI"
```

### 2. Create a Virtual Environment (Optional but recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 3. Install Dependencies
Make sure you have Django and required ML libraries installed:
```bash
pip install django pandas scikit-learn pymysql python-dotenv
```

### 4. Apply Migrations
Set up your SQLite database structure:
```bash
python3 manage.py migrate
```

### 5. Run the Server
```bash
python3 manage.py runserver
```

Open your browser and navigate to: **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

## 🔄 Retraining the Model

The model is automatically trained upon the first execution. 
If you want to use a **larger or updated dataset**, simply replace `Dataset/Symptom2Disease.csv` with your new data, then **delete** the saved model file:
```bash
rm model/symptom_classifier.pkl
```
Restart the server, and SymptoTrack AI will automatically build a new predictive model from the latest data!

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).
