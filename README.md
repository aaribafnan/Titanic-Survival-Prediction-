# 🚢 Titanic Survival Prediction (End-to-End Machine Learning Project)

An **end-to-end Machine Learning project** that predicts whether a passenger survived the Titanic disaster.  
This project demonstrates the complete ML pipeline — from **data preprocessing** and **model training** to **interactive deployment using Streamlit**.

---

## 🧭 Project Overview

The Titanic dataset is one of the most iconic datasets in data science.  
This project uses it to build a predictive model that determines the likelihood of a passenger's survival based on features such as:
- Age  
- Sex  
- Passenger Class (Pclass)  
- Fare  
- Number of Siblings/Spouses (SibSp)  
- Number of Parents/Children (Parch)  
- Embarked Port  

---

## 🌊 End-to-End Workflow

Data → Preprocessing → Model Training → Evaluation → Streamlit App → Predictions


Each stage of the ML lifecycle is modular and reproducible — built for clarity and scalability.

---

## 🏗️ Folder Structure

```bash
titanic_survival_prediction/
├── data/
│   ├── raw/
│   │   └── titanic.csv                 # Original dataset
│   └── processed/
│       ├── train_processed.csv         # Cleaned training data
│       └── test_processed.csv          # Cleaned test data
│
├── notebooks/
│   ├── 01_eda.ipynb                    # Data exploration and visualization
│   └── 02_model_training.ipynb         # Model training and testing
│
├── src/
│   ├── data_preprocessing.py           # Cleaning, encoding, feature prep
│   ├── model.py                        # Train, evaluate, save/load model
│   ├── predict.py                      # Predict survival on new inputs
│   ├── utils.py                        # Helper functions
│   └── config.py                       # Central config for paths/params
│
├── models/
│   └── titanic_model.pkl               # Trained ML model
│
├── app/
│   ├── app.py                          # Main Streamlit app
│   ├── pages/
│   │   ├── 1_Home.py                   # Overview and project intro
│   │   ├── 2_EDA_Dashboard.py          # Interactive data visualization
│   │   └── 3_Prediction.py             # Passenger survival prediction
│   ├── assets/
│   │   ├── styles.css                  # Optional CSS styling
│   │   └── titanic_banner.png          # App banner/logo
│   └── helpers.py                      # UI + model utility functions
│
├── README.md                           # Project documentation
├── requirements.txt                    # Dependencies list
├── setup.py                            # Optional: package setup file
└── .gitignore                          # Ignore files and directories
```

## 🚀 Live Demo

You can view and interact with the live application here:

**[View Project](https://titanic-survival-prediction-dtc.streamlit.app/Home)**