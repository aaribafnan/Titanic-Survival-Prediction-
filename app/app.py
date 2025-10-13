# app/app.py

import streamlit as st

st.set_page_config(
    page_title="Titanic Survival Predictor",
    page_icon="🚢",
    layout="wide"
)

# This is the main page of the multi-page app.
# We can keep it simple, just guiding the user.
st.title("Welcome to the Titanic Survival Prediction App!")
st.sidebar.success("Select a page above to begin.")

st.markdown(
    """
    This application uses a machine learning model to predict whether a 
    passenger would have survived the Titanic disaster.
    
    ### How to use the app:
    
    1.  Navigate to the **Home** page to learn more about the project.
    2.  Explore the **EDA Dashboard** to see interactive visualizations of the Titanic dataset.
    3.  Go to the **Prediction** page to enter passenger details and get a survival prediction.
    
    ---
    
    Select a page from the sidebar to get started!
    """
)