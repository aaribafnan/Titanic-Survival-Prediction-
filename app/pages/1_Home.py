# app/pages/1_Home.py

import streamlit as st

st.title("🚢 Project Overview")
# Correct Line
st.image("app/assets/titanic_banner.png")

st.header("The Challenge")
st.markdown(
    """
    The sinking of the Titanic is one of the most infamous shipwrecks in history. 
    On April 15, 1912, during her maiden voyage, the widely considered "unsinkable" RMS Titanic 
    sank after colliding with an iceberg. Unfortunately, there weren’t enough lifeboats 
    for everyone onboard, resulting in the death of 1502 out of 2224 passengers and crew.
    
    While there was some element of luck involved in surviving, it seems some groups of 
    people were more likely to survive than others.
    
    This project uses machine learning to build a model that predicts which passengers 
    survived the tragedy based on their personal information.
    """
)

st.header("About the App")
st.markdown(
    """
    This Streamlit application allows you to:
    - **Explore the Data:** An interactive dashboard provides insights into the passenger demographics and survival rates.
    - **Make Predictions:** Use our trained model to predict survival for a hypothetical passenger by providing their details.
    """
)