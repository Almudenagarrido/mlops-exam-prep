import joblib
from flask import Flask, request, jsonify, Response
import numpy as np
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST  # NEW

# NEW: counter of predictions, labelled by species
PREDICTION_COUNTER = Counter(
    'iris_prediction_count',
    'Contador de predicciones del modelo Iris por especie',
    ['species']
)

# Load the trained model
try:
    model = joblib.load('model.pkl')
except FileNotFoundError:
    print("Error: 'model.pkl' no encontrado. Ejecuta primero el script de entrenamiento.")
    model = None

app = Flask(__name__)

# NEW: endpoint that Prometheus scrapes
@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({'error': 'Modelo no cargado.'}), 500
    try:
        data = request.get_json(force=True)
        features = np.array(data['features']).reshape(1, -1)
        prediction = model.predict(features)
        prediction_int = int(prediction[0])

        species_map = {0: 'setosa', 1: 'versicolor', 2: 'virginica'}
        predicted_species = species_map.get(prediction_int, 'unknown')

        # NEW: increase the counter for the predicted species
        PREDICTION_COUNTER.labels(species=predicted_species).inc()

        return jsonify({'prediction': prediction_int, 'species': predicted_species})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)