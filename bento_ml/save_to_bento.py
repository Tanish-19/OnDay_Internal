import bentoml
from pycaret.regression import load_model

print("--- Loading PyCaret Model ---")
# Load your existing model.pkl
model = load_model('model')

print("--- Saving to BentoML Store ---")
# PyCaret models are technically Scikit-Learn pipelines under the hood, 
# so we use BentoML's sklearn flavor to package it.
saved_model = bentoml.sklearn.save_model("diabetes_model", model)

print(f"SUCCESS: Model saved to BentoML as {saved_model.tag}")