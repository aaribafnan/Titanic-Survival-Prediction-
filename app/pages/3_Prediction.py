# app/pages/3_Prediction.py

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from helpers import predict_survival # Import our function

st.title("🔮 Passenger Survival Prediction")
st.markdown("Enter the passenger's details below to predict their chance of survival.")

# --- Input Form ---
with st.form("prediction_form"):
    st.header("Passenger Details")
    
    # Create columns for a cleaner layout
    col1, col2, col3 = st.columns(3)
    
    with col1:
        pclass = st.selectbox("Passenger Class (Pclass)", options=[1, 2, 3], index=0)
        sex = st.selectbox("Sex", options=['male', 'female'], index=1)
        embarked = st.selectbox("Port of Embarkation", options=['S', 'C', 'Q'], index=0)

    with col2:
        age = st.number_input("Age", min_value=0, max_value=100, value=30, step=1)
        sibsp = st.slider("Number of Siblings/Spouses Aboard (SibSp)", 0, 10, 1)
        parch = st.slider("Number of Parents/Children Aboard (Parch)", 0, 10, 0)
        
    with col3:
        fare = st.number_input("Fare", min_value=0.0, max_value=600.0, value=75.0, format="%.2f")

    # The submit button for the form
    submit_button = st.form_submit_button(label="Predict Survival")

# --- Prediction Logic ---
if submit_button:
    # Create a dictionary from the inputs
    input_data = {
        'Pclass': [pclass],
        'Sex': [sex],
        'Age': [age],
        'SibSp': [sibsp],
        'Parch': [parch],
        'Fare': [fare],
        'Embarked': [embarked]
    }
    
    # Convert to DataFrame
    input_df = pd.DataFrame(input_data)
    
    st.write("---")
    st.subheader("Prediction Result")
    
    with st.spinner("Analyzing the passenger's fate..."):
        prediction, probability = predict_survival(input_df)

    if prediction != "Error":
        # Display the result
        if prediction == 1:
            st.success("🎉 This passenger was likely to **SURVIVE!**")
        else:
            st.error("💔 This passenger was likely to **NOT SURVIVE.**")

        # Display probability with a gauge chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=probability * 100,
            title={'text': "Survival Probability"},
            gauge={'axis': {'range': [None, 100]},
                   'bar': {'color': "green" if prediction == 1 else "red"},
                   'steps': [
                       {'range': [0, 50], 'color': "lightgray"},
                       {'range': [50, 100], 'color': "gray"}],
                   }
        ))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.error(f"An error occurred during prediction: {probability}")