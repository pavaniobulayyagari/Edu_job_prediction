import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier

# Load dataset
df = pd.read_csv("job_dataset.csv")

# Create encoders
degree_encoder = LabelEncoder()
spec_encoder = LabelEncoder()
job_encoder = LabelEncoder()

# Encode dataset columns
df['Degree'] = degree_encoder.fit_transform(df['Degree'])
df['Specialization'] = spec_encoder.fit_transform(df['Specialization'])
df['JobRole'] = job_encoder.fit_transform(df['JobRole'])

# Features and target
X = df[['Degree', 'Specialization', 'CGPA']]
y = df['JobRole']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Prediction function
def predict_job(degree, specialization, cgpa):
    deg_encoded = degree_encoder.transform([degree])[0]
    spec_encoded = spec_encoder.transform([specialization])[0]

    prediction = model.predict([[deg_encoded, spec_encoded, cgpa]])

    job_role = job_encoder.inverse_transform(prediction)[0]

    return job_role
