from flask import Flask, render_template, request
import joblib
import os
from ml.feature_extractor import extract_features

app = Flask(__name__)

# Absolute model path (important for deployment)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "phishing_model.pkl")

# Load trained model
model = joblib.load(MODEL_PATH)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        url = request.form["url"]
        features = extract_features(url)
        prediction = model.predict([features])[0]
        result = "⚠️ Phishing Website" if prediction == 1 else "✅ Legitimate Website"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
