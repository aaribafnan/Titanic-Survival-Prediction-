# --- 1. Import Necessary Libraries ---
import pandas as pd
import pickle
import os

# --- 2. Define a Feature Engineering Function ---
# This function handles steps that your ColumnTransformer CANNOT do,
# like creating new columns from existing ones.
def feature_engineer(df):
    """
    Applies feature engineering steps that must happen BEFORE scaling and encoding.
    """
    print("Starting feature engineering...")
    
    # Create 'FamilySize' from 'SibSp' and 'Parch'
    if 'SibSp' in df.columns and 'Parch' in df.columns:
        df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
        print("Created 'FamilySize' feature.")
    
    # NOTE: We do NOT handle missing values or encoding here.
    # The preprocessor.pkl will do that using the rules it learned from the training data.
    
    print("Feature engineering complete!")
    return df

# --- 3. Define the Main Prediction Function ---
def make_predictions(input_data_path):
    """
    Loads saved objects, engineers features, processes new data,
    and returns predictions.
    """
    try:
        # Load the Preprocessor and Model
        print("Loading saved objects from 'model/' directory...")
        with open('model/preprocessor.pkl', 'rb') as f:
            preprocessor = pickle.load(f)
        with open('model/model.pkl', 'rb') as f:
            model = pickle.load(f)
        print("Objects loaded successfully! ❤️")

        # Load the Raw Unseen Data
        print(f"Loading new raw data from {input_data_path}...")
        new_data = pd.read_csv(input_data_path)
        original_data = new_data.copy()
        
        # Step 1: Apply ONLY the feature engineering function
        engineered_data = feature_engineer(new_data)
        
        # Step 2: Apply the loaded ColumnTransformer (preprocessor.pkl)
        # It will handle missing values, scaling, and one-hot encoding correctly.
        print("Transforming the engineered data using the loaded preprocessor...")
        # Note: The preprocessor expects the original columns, so we pass the engineered_data
        new_data_transformed = preprocessor.transform(engineered_data)

        # Make Predictions
        print("Making predictions...")
        predictions = model.predict(new_data_transformed)
        prediction_probabilities = model.predict_proba(new_data_transformed)

        # Add Predictions to the Original Data
        original_data['Predicted_Survived'] = predictions
        original_data['Survival_Probability'] = prediction_probabilities[:, 1]
        
        print("Predictions are ready!")
        return original_data

    except FileNotFoundError as e:
        print(f"Error: {e}. Make sure the model/preprocessor/data files are in the correct path.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

# --- Main Execution Block ---
if __name__ == "__main__":
    # Use a raw string (r'...') for Windows paths to avoid errors with backslashes
    unseen_data_file = r'C:\Md Shahid\Liabilities\ML Algos\Classification\data\test.csv'
    
    if os.path.exists(unseen_data_file):
        # Call the function to get predictions
        prediction_results = make_predictions(unseen_data_file)
        
        if prediction_results is not None:
            print("\n--- Prediction Results ---")
            print(prediction_results.head())
            
            # Save the results to a new CSV file
            output_file = 'prediction_results.csv'
            prediction_results.to_csv(output_file, index=False)
            print(f"\nResults saved to '{output_file}'")
    else:
        print(f"Error: The file '{unseen_data_file}' was not found.")