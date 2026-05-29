import pandas as pd
from sklearn.datasets import load_diabetes
from pycaret.regression import *

print("--- Step 1: Loading Diabetes Dataset ---")
diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

print("--- Step 2: Initializing PyCaret Setup ---")

setup(data=df, 
      target='target', 
      session_id=123, 
      log_experiment=True, 
      experiment_name='diabetes_regression_project')

print("--- Step 3: Comparing Models & Finding the Optimal Architecture ---")
# Now PyCaret knows what data to use
best_discovered_model = compare_models(verbose=True)

print("--- Step 4: Saving the Best Model ---")
# Saves the model pipeline as 'model.pkl' for your DVC/Jenkins pipeline
save_model(best_discovered_model, 'model')

print("SUCCESS: Model trained and saved!")