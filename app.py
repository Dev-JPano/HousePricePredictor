from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    income = float(request.form["income"])
    age = float(request.form["age"])
    rooms = float(request.form["rooms"])

    features = np.array([[income, age, rooms]])

    prediction = model.predict(features)

    result = round(prediction[0], 2)

    return render_template("index.html", prediction_text = result)


if __name__ == "__main__":
    app.run(debug=True)