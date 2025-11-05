from flask import Flask, render_template, request, jsonify
import os
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        distance = float(request.form['distance'])
        order_size = int(request.form['order_size'])
        traffic = request.form['traffic']
        weather = request.form['weather']

        # Simulated model logic
        base_time = distance * 5 + order_size * 2
        if traffic == 'High':
            base_time *= 1.3
        elif traffic == 'Medium':
            base_time *= 1.1

        if weather == 'Rainy':
            base_time *= 1.2

        predicted_time = round(base_time + random.uniform(-3, 3), 2)
        return jsonify({'predicted_time': predicted_time})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
