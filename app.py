from flask import Flask, request, render_template
import joblib
import numpy as np

app = Flask(__name__)

# Load saved model and scaler
model = joblib.load("house_model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        try:
            # Get form data
            area = float(request.form["area"])
            bedrooms = int(request.form["bedrooms"])
            baths = int(request.form["baths"])
            latitude = float(request.form["latitude"])
            longitude = float(request.form["longitude"])

            # Prepare features
            features = np.array([[area, bedrooms, baths, latitude, longitude]])
            features_scaled = scaler.transform(features)

            # Predict
            price = model.predict(features_scaled)[0]
            prediction = f"Predicted House Price: {price:,.2f} PKR"
        except Exception as e:
            prediction = f"Error: {e}"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
