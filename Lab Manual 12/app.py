
import numpy as np
from flask import Flask, render_template, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load('model_LGR.pkl')

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():

    try:
        data = request.json

        features = np.array([[
            data['Pclass'],
            data['Sex'],
            data['Age'],
            data['SibSp'],
            data['Parch'],
            data['Fare'],
            data['Embarked']
        ]])

        prediction = int(model.predict(features)[0])

        return jsonify({
            'success': True,
            'prediction': prediction
        })

    except Exception as e:

        return jsonify({
            'success': False,
            'error': str(e)
        })


if __name__ == '__main__':
    app.run(debug=True)
