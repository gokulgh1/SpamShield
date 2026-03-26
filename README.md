# 🛡 SpamShield: Intelligent Email Spam Detection System

SpamShield is a Flask-based AIML web application that detects whether an email/message is **Spam** or **Not Spam** using machine learning.

## 🚀 Features
- Email **Subject + Body** analysis
- Detects **Spam / Not Spam**
- Shows **Confidence Score**
- Highlights **Suspicious Keywords**
- Displays **Spam Risk Meter**
- Tracks **Scan History**
- Includes **Admin Dashboard**
- Supports **.txt file upload**
- Provides **sample spam/safe inputs**

## 🧠 AIML Used
This project uses:
- **TF-IDF Vectorization**
- **Naive Bayes**
- **Logistic Regression**
- **Linear SVM** (Best Model)

### Best Model Accuracy
- **Linear SVM Accuracy:** `97.40%`

## 📂 Project Structure

```bash
SpamShield/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── model/
│   ├── spam_model.pkl
│   └── vectorizer.pkl
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── history.html
│   └── dashboard.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── data/
    └── spam.csv