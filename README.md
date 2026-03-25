# Edu Job Prediction System

## Overview
A Machine Learning powered web application that predicts potential job roles for students based on their academic background.

## Setup Instructions
1. Install dependencies:
   `pip install -r requirements.txt`
2. Train the model (Crucial step!):
   `python model_training.py`
3. Run the application:
   `streamlit run streamlit_app.py`

## Features
- **Authentication:** Secure Login/Signup using JSON storage.
- **Profile Management:** Users can save and edit their CGPA and Degree.
- **Machine Learning:** Uses a Decision Tree Classifier to predict roles.
- **Data Viz:** Displays job role distribution from the dataset.