from flask import Flask, render_template, request
import joblib
from datetime import datetime

app = Flask(__name__)

# Load trained model and vectorizer
model = joblib.load("model/spam_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

# Temporary history
scan_history = []

# Suspicious spam words list
spam_keywords = [
    "free", "win", "winner", "offer", "click", "urgent",
    "prize", "claim", "cash", "reward", "limited", "buy now",
    "congratulations", "exclusive", "discount"
]

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        subject = request.form.get('subject', '')
        message = request.form.get('message', '')

        # Read uploaded txt file if provided
        uploaded_file = request.files.get('file')
        if uploaded_file and uploaded_file.filename.endswith('.txt'):
            file_text = uploaded_file.read().decode('utf-8', errors='ignore')
            message = file_text if file_text.strip() else message

        full_text = subject + " " + message

        # Transform text
        text_vector = vectorizer.transform([full_text])

        # Predict
        prediction = model.predict(text_vector)[0]

        # Confidence score
        try:
            confidence = abs(model.decision_function(text_vector)[0])
            confidence_percent = min(round(confidence * 20 + 50, 2), 99.9)
        except:
            confidence_percent = 95.0

        result = "Spam" if prediction == 1 else "Not Spam"

        # Find suspicious words
        found_keywords = [word for word in spam_keywords if word in full_text.lower()]

        # Explanation
        if result == "Spam":
            explanation = "This message contains suspicious promotional or scam-like patterns."
        else:
            explanation = "This message appears to be safe and does not strongly match spam patterns."

        scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Word and character count
        word_count = len(full_text.split())
        char_count = len(full_text)

        # Save to temporary history
        scan_history.append({
            "subject": subject,
            "message": message[:100] + "..." if len(message) > 100 else message,
            "result": result,
            "time": scan_time
        })

        return render_template(
            'result.html',
            subject=subject,
            message=message,
            result=result,
            confidence=confidence_percent,
            keywords=found_keywords,
            explanation=explanation,
            scan_time=scan_time,
            word_count=word_count,
            char_count=char_count
        )

    return render_template('index.html')

@app.route('/history')
def history():
    return render_template('history.html', history=scan_history[::-1])

@app.route('/dashboard')
def dashboard():
    total_scans = len(scan_history)
    spam_count = sum(1 for item in scan_history if item["result"] == "Spam")
    ham_count = total_scans - spam_count

    return render_template(
        'dashboard.html',
        total_scans=total_scans,
        spam_count=spam_count,
        ham_count=ham_count
    )

if __name__ == '__main__':
    app.run(debug=True)