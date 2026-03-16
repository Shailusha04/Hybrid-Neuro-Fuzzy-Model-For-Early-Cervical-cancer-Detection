
from flask import Flask, request, jsonify, render_template
import os
import cv2
import numpy as np

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'})

    image = request.files['image']
    img = cv2.imdecode(np.frombuffer(image.read(), np.uint8), cv2.IMREAD_COLOR)

    # Dummy fuzzy-ensemble output (replace with real model)
    classes = ['Dyskeratotic','Koilocytotic','Metaplastic','Parabasal','SuperficialIntermediate']
    prediction = np.random.choice(classes)

    return jsonify({'prediction': prediction})

if __name__ == '__main__':
    app.run(debug=True)
