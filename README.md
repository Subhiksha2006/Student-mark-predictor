# AI Student Predictor

A complete machine learning project that predicts student marks based on study hours using Python, pandas, scikit-learn, and Flask.

## Features

- **Machine Learning Model**: Linear regression model trained to predict student marks
- **High Accuracy**: 94.69% R² score accuracy
- **Web Interface**: Interactive Flask web application
- **API Endpoint**: RESTful API for programmatic access
- **Responsive Design**: Mobile-friendly web interface

## Project Structure

```
AI-Student-Predictor/
├── data/
│   └── student_data.csv          # Training dataset
├── models/
│   └── student_marks_model.pkl   # Trained model (created after training)
├── templates/
│   └── index.html               # Web interface template
├── static/
│   └── style.css                # Additional CSS styles
├── train_model.py               # Model training script
├── app.py                       # Flask web application
├── requirements.txt              # Python dependencies
└── README.md                    # This file
```

## Installation

1. **Clone or download the project**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### 1. Train the Model

Run the training script to train the linear regression model:
```bash
python train_model.py
```

This will:
- Load the dataset from `data/student_data.csv`
- Train a linear regression model
- Display accuracy metrics
- Save the trained model to `models/student_marks_model.pkl`

### 2. Run the Web Application

Start the Flask development server:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

### 3. Make Predictions

#### Web Interface
- Open your browser and navigate to `http://localhost:5000`
- Enter study hours in the input field
- Click "Predict Marks" to see the predicted score

#### API Access
Make POST requests to the `/api/predict` endpoint:

```bash
curl -X POST http://localhost:5000/api/predict \
  -H "Content-Type: application/json" \
  -d '{"study_hours": 5.5}'
```

**Response format:**
```json
{
  "study_hours": 5.5,
  "predicted_marks": 64.23
}
```

## Model Details

- **Algorithm**: Linear Regression
- **Features**: Study hours (independent variable)
- **Target**: Student marks (dependent variable)
- **Accuracy**: 94.69% (R² Score)
- **MSE**: 20.27
- **RMSE**: 4.50

## Dataset

The dataset contains 30 samples with:
- `study_hours`: Number of hours studied (0.5 to 12 hours)
- `marks`: Corresponding marks obtained (15 to 100%)

## Requirements

- Python 3.8+
- pandas >= 1.3.0
- numpy >= 1.21.0
- scikit-learn >= 1.0.0
- Flask >= 2.0.0
- joblib >= 1.0.0

## Technical Details

### Model Training Process

1. **Data Loading**: Load dataset from CSV file
2. **Data Splitting**: 80% training, 20% testing
3. **Model Training**: Fit linear regression model
4. **Evaluation**: Calculate MSE, RMSE, and R² score
5. **Model Saving**: Save trained model using joblib

### Web Application Features

- **Input Validation**: Ensures positive study hours
- **Error Handling**: Graceful error messages
- **Real-time Predictions**: AJAX-based predictions
- **Responsive Design**: Works on desktop and mobile
- **Model Information**: Displays accuracy and algorithm details

## Example Predictions

Based on the trained model:
- 1 hour study → ~27% marks
- 5 hours study → ~60% marks
- 8 hours study → ~85% marks
- 10 hours study → ~100% marks

## Deployment

### Render Deployment

This application is ready for deployment on Render with proper port configuration.

#### Option 1: Using render.yaml (Recommended)
1. Push your code to a Git repository
2. Connect your repository to Render
3. Render will automatically detect the `render.yaml` file and configure the deployment

#### Option 2: Using Procfile
1. Push your code to a Git repository  
2. Create a new Web Service on Render
3. Connect your repository
4. Set the following environment variables:
   - `PORT`: 10000 (or any port you prefer)
   - `FLASK_ENV`: production
5. Set the start command to: `python app.py`

#### Environment Variables
- `PORT`: Port number for the application (default: 5000)
- `FLASK_ENV`: Environment mode (development/production, default: production)

### Local Development
```bash
# Set development environment
export FLASK_ENV=development
python app.py
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!

## Support

If you encounter any problems or have questions, please create an issue in this repository.
