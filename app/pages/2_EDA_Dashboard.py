# app/pages/2_EDA_Dashboard.py

import streamlit as st
import pandas as pd
import plotly.express as px

st.title("📊 Exploratory Data Analysis Dashboard")

# Load the training data for visualization
try:
    df = pd.read_csv("data/train.csv") # Assumes you have a 'data' folder with 'train.csv'

    st.header("Dataset Overview")
    st.dataframe(df.head())
    st.write(f"The dataset contains **{df.shape[0]}** rows and **{df.shape[1]}** columns.")

    # --- Visualizations ---
    st.header("Visualizing Passenger Demographics & Survival")

    # Survival Rate Pie Chart
    survival_counts = df['Survived'].value_counts()
    fig_pie = px.pie(
        values=survival_counts.values, 
        names=['Did Not Survive', 'Survived'], 
        title='Overall Survival Rate',
        color_discrete_sequence=px.colors.sequential.Aggrnyl
    )
    st.plotly_chart(fig_pie, use_container_width=True)

    # Bivariate Analysis
    col1, col2 = st.columns(2)

    with col1:
        # Survival by Pclass
        fig_pclass = px.histogram(df, x='Pclass', color='Survived', barmode='group', title='Survival by Passenger Class')
        st.plotly_chart(fig_pclass, use_container_width=True)
        
        # Age Distribution
        fig_age = px.histogram(df, x='Age', nbins=50, title='Age Distribution of Passengers')
        st.plotly_chart(fig_age, use_container_width=True)

    with col2:
        # Survival by Sex
        fig_sex = px.histogram(df, x='Sex', color='Survived', barmode='group', title='Survival by Sex')
        st.plotly_chart(fig_sex, use_container_width=True)

        # Fare Distribution
        fig_fare = px.histogram(df, x='Fare', nbins=50, title='Fare Distribution')
        st.plotly_chart(fig_fare, use_container_width=True)

except FileNotFoundError:
    st.error("The `train.csv` file was not found. Please place it in a `data` directory in the root folder.")