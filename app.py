from flask import Flask, render_template, request
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

app = Flask(__name__)

# Load dataset
data = pd.read_csv("data.csv")

# Train model (same logic as main.py)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data["text"])
y = data["label"]

model = MultinomialNB()
model.fit(X, y)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = ""
    if request.method == "POST":
        user_text = request.form["message"]
        vec = vectorizer.transform([user_text])
        prediction = model.predict(vec)[0]

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)

