from flask import Flask, request, render_template
import mysql.connector
import pandas as pd
from pycaret.regression import load_model, predict_model

app = Flask(__name__)

# 1. Load the PyCaret model
# We use '../model' because app.py is in the flask_app folder, but the model is in the root folder
model = load_model('model')

# 2. Database Configuration
# Update the password to match your local MySQL setup!
db_config = {
    'host': 'localhost',
    'user': 'root', 
    'password': '', 
    'database': 'ml_predictions'
}

def log_to_database(data_dict, prediction):
    """Connects to MySQL and logs the incoming features and outgoing prediction"""
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        
        query = """
            INSERT INTO diabetes_logs 
            (age, sex, bmi, bp, s1, s2, s3, s4, s5, s6, predicted_progression) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            float(data_dict['age']), float(data_dict['sex']), float(data_dict['bmi']),
            float(data_dict['bp']), float(data_dict['s1']), float(data_dict['s2']),
            float(data_dict['s3']), float(data_dict['s4']), float(data_dict['s5']),
            float(data_dict['s6']), float(prediction)
        )
        
        cursor.execute(query, values)
        conn.commit()
        cursor.close()
        conn.close()
        print("Successfully logged to database.")
    except Exception as e:
        print(f"Database error: {e}")

@app.route('/')
def home():
    # Renders the HTML Business UI
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Extract form data into a dictionary
        form_data = request.form.to_dict()
        
        # Convert dictionary into a Pandas DataFrame for PyCaret
        input_df = pd.DataFrame([form_data])
        
        # Ensure all columns are numeric before feeding to the model
        input_df = input_df.apply(pd.to_numeric)
        
        # Generate the regression prediction
        predictions = predict_model(model, data=input_df)
        
        # Extract the exact prediction number (PyCaret outputs this as 'prediction_label')
        final_prediction = predictions['prediction_label'][0]
        
        # Log everything to the MySQL database
        log_to_database(form_data, final_prediction)
        
        # Send the final number back to the screen
        return render_template('index.html', prediction_text=f'Predicted Disease Progression Score: {final_prediction:.2f}')

if __name__ == "__main__":
    app.run(debug=True, port=5001)