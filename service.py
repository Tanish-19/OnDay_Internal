import bentoml
import pandas as pd

# 1. Initialize the new BentoML Service using a Class decorator
@bentoml.service(
    name="diabetes_prediction_service"
)
class DiabetesPredictor:
    
    def __init__(self):
        # 2. Load the model from the local store into memory when the server starts
        self.model = bentoml.sklearn.load_model("diabetes_model:latest")

    # 3. Create the API endpoint
    @bentoml.api
    def predict(self, input_data: dict) -> dict:
        
        # Convert the incoming JSON dictionary into a Pandas DataFrame
        df = pd.DataFrame([input_data])
        
        # Run the prediction using the loaded model
        prediction = self.model.predict(df)
        
        # Return the prediction as a JSON response
        return {"predicted_progression": float(prediction[0])}