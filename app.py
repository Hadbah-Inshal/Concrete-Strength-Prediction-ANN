
from flask import Flask, render_template, request
import tensorflow as tf
import joblib
import numpy as np

app = Flask(__name__)

# Load trained ANN and scaler
model = tf.keras.models.load_model("ann_model.keras")
scaler = joblib.load("scaler.pkl")


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        cement = float(request.form['cement'])
        slag = float(request.form['slag'])
        fly_ash = float(request.form['fly_ash'])
        water = float(request.form['water'])
        superplasticizer = float(request.form['superplasticizer'])
        coarse = float(request.form['coarse'])
        fine = float(request.form['fine'])
        age = float(request.form['age'])

        values = np.array([[
            cement, slag, fly_ash, water,
            superplasticizer, coarse, fine, age
        ]])

        if not np.isfinite(values).all() or (values < 0).any():
            return render_template(
                'index.html',
                error="Please enter valid non-negative numbers."
            )

        scaled_values = scaler.transform(values)

        prediction = model.predict(scaled_values, verbose=0)

        result = round(float(prediction[0][0]), 2)

        return render_template(
            'result.html',
            prediction=result
        )

    except (ValueError, TypeError):
        return render_template(
            'index.html',
            error="Please fill in all fields with valid numbers."
        )


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
