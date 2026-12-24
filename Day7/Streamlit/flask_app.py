
from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle
import os

from sklearn.datasets import load_breast_cancer

app = Flask(__name__)

# Load dataset information
data = load_breast_cancer()
feature_names = list(data.feature_names)
target_names = list(data.target_names)

# Load trained models
MODEL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "classification_models.pkl"
)

with open(MODEL_PATH, "rb") as file:
    models = pickle.load(file)


# Home page
@app.route("/")
def home():
    defaults = data.data.mean(axis=0).tolist()

    return render_template(
        "index.html",
        features=feature_names,
        defaults=defaults,
        models=list(models.keys())
    )


# REST API for prediction
@app.route("/api/predict", methods=["POST"])
def predict():

    try:
        input_data = request.get_json()

        if not input_data:
            return jsonify({"error": "No JSON data received"}), 400

        selected_model = input_data.get("model")
        features = input_data.get("features")

        if selected_model not in models:
            return jsonify({"error": "Invalid model selected"}), 400

        if not isinstance(features, dict):
            return jsonify({"error": "Features must be a JSON object"}), 400

        missing = [
            name for name in feature_names
            if name not in features
        ]

        if missing:
            return jsonify({
                "error": "Missing features",
                "missing_features": missing
            }), 400

        # Prepare input
        values = []

        for name in feature_names:
            try:
                value = float(features[name])
                if not pd.notna(value):
                    raise ValueError()
                values.append(value)
            except (TypeError, ValueError):
                return jsonify({
                    "error": f"Invalid value for {name}"
                }), 400

        input_df = pd.DataFrame(
            [values],
            columns=feature_names
        )

        # Prediction using selected model
        prediction = models[selected_model].predict(input_df)[0]

        # Prediction using all models
        all_results = {}

        for name, model in models.items():
            pred = model.predict(input_df)[0]

            all_results[name] = target_names[int(pred)]

        return jsonify({
            "success": True,
            "selected_model": selected_model,
            "prediction": target_names[int(prediction)],
            "all_model_predictions": all_results
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
