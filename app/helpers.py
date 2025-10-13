# app/helpers.py

import pickle
import pandas as pd

# This is the feature engineering function we created before.
def feature_engineer(df):
    """
    Applies feature engineering steps that must happen BEFORE scaling and encoding.
    """
    if 'SibSp' in df.columns and 'Parch' in df.columns:
        df['FamilySize'] = df['SibSp'] + df['Parch'] + 1
    return df

# Let's create a single prediction function that handles everything.
def predict_survival(input_df):
    """
    Loads saved objects, engineers features, processes new data,
    and returns prediction and probability.
    
    Args:
        input_df (pd.DataFrame): A DataFrame with the user's input.
        
    Returns:
        tuple: A tuple containing the prediction (0 or 1) and the probability.
    """
    try:
        # Load the preprocessor and model
        with open('model/preprocessor.pkl', 'rb') as f:
            preprocessor = pickle.load(f)
        with open('model/model.pkl', 'rb') as f:
            model = pickle.load(f)

        # Apply feature engineering
        engineered_df = feature_engineer(input_df)

        # Apply the preprocessor (scaler, one-hot encoder, etc.)
        transformed_df = preprocessor.transform(engineered_df)

        # Make predictions
        prediction = model.predict(transformed_df)
        probability = model.predict_proba(transformed_df)
        
        # Return the first (and only) prediction and its probability
        return prediction[0], probability[0][1]

    except FileNotFoundError:
        # Handle case where model files are not found
        return "Error", "Model or preprocessor files not found."
    except Exception as e:
        # Handle other potential errors
        return "Error", str(e)