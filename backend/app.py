from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model, scaler, and feature names
# model = joblib.load('D:\Projects\Parkinsons_disease\backend\ensemble_parkinson_model.pkl')
# scaler = joblib.load('D:\Projects\Parkinsons_disease\backend\scaler.pkl')
# feature_names = joblib.load('D:\Projects\Parkinsons_disease\backend\feature_names.pkl')

model = joblib.load('D:/Projects/Parkinsons_disease/backend/ensemble_parkinson_model.pkl')
scaler = joblib.load('D:/Projects/Parkinsons_disease/backend/scaler.pkl')
feature_names = joblib.load('D:/Projects/Parkinsons_disease/backend/feature_names.pkl')


@app.route('/')
def home():
    return "Parkinson's Prediction API Running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    try:
        # Extract features in correct order
        input_values = [data[feature] for feature in feature_names]
        input_scaled = scaler.transform([input_values])
        prediction = model.predict(input_scaled)[0]
        proba = model.predict_proba(input_scaled)[0]
        
        result = {
            'prediction': int(prediction),
            'result_text': 'Parkinson’s Detected' if prediction == 1 else 'No Parkinson’s Detected',
            'probability_no_PD': round(proba[0], 2),
            'probability_PD': round(proba[1], 2)
        }
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
