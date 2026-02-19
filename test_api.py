import requests
import json

def test_api():
    """Test the Flask API endpoints"""
    
    base_url = "http://127.0.0.1:5000"
    
    print("Testing AI Student Predictor API")
    print("=" * 40)
    
    # Test data
    test_cases = [1, 3, 5, 7, 9]
    
    for hours in test_cases:
        try:
            # Make API request
            response = requests.post(
                f"{base_url}/api/predict",
                json={"study_hours": hours}
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"Study Hours: {hours}h → Predicted Marks: {result['predicted_marks']}%")
            else:
                print(f"Error for {hours} hours: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("Error: Flask server is not running. Please start it with: python app.py")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    print("\nAPI test completed!")

if __name__ == "__main__":
    test_api()