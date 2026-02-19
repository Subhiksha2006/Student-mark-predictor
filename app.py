from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import os

app = Flask(__name__)

# Load the trained model
model_path = 'models/student_marks_model.pkl'
if os.path.exists(model_path):
    model = joblib.load(model_path)
    print(f"Model loaded successfully from {model_path}")
else:
    print(f"Error: Model not found at {model_path}")
    model = None

@app.route('/')
def home():
    """Render the main page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        # Get the study hours from the request
        study_hours = float(request.form['study_hours'])
        
        # Validate input
        if study_hours < 0:
            return jsonify({'error': 'Study hours must be positive'}), 400
        
        # Make prediction
        prediction = model.predict([[study_hours]])
        predicted_marks = prediction[0]
        
        # Round to 2 decimal places
        predicted_marks = round(predicted_marks, 2)
        
        # Ensure marks don't exceed 100
        if predicted_marks > 100:
            predicted_marks = 100
        
        return jsonify({
            'study_hours': study_hours,
            'predicted_marks': predicted_marks
        })
    
    except ValueError:
        return jsonify({'error': 'Invalid input. Please enter a valid number.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for programmatic access"""
    if model is None:
        return jsonify({'error': 'Model not loaded'}), 500
    
    try:
        data = request.get_json()
        study_hours = float(data['study_hours'])
        
        if study_hours < 0:
            return jsonify({'error': 'Study hours must be positive'}), 400
        
        prediction = model.predict([[study_hours]])
        predicted_marks = round(prediction[0], 2)
        
        if predicted_marks > 100:
            predicted_marks = 100
        
        return jsonify({
            'study_hours': study_hours,
            'predicted_marks': predicted_marks
        })
    
    except (ValueError, KeyError):
        return jsonify({'error': 'Invalid input. Please provide study_hours as a number.'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Get port from environment variable (for Render deployment) or use default
    port = int(os.environ.get('PORT', 5000))
    
    # Run the app
    # In production (like Render), debug should be False
    debug_mode = os.environ.get('FLASK_ENV') == 'development'
    
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
