import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

def train_model():
    # 1. Load Dataset
    df = pd.read_csv("job_dataset.csv")

    # 2. Preprocessing
    le_degree = LabelEncoder()
    le_spec = LabelEncoder()
    le_job = LabelEncoder()

    df['Degree_Enc'] = le_degree.fit_transform(df['Degree'])
    df['Spec_Enc'] = le_spec.fit_transform(df['Specialization'])
    df['JobRole_Enc'] = le_job.fit_transform(df['JobRole'])

    # Features and Target
    X = df[['Degree_Enc', 'Spec_Enc', 'CGPA']]
    y = df['JobRole_Enc']

    # 3. Train Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Train Model
    model = DecisionTreeClassifier()
    model.fit(X_train, y_train)

    # 5. Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model Training Complete. Accuracy: {acc*100:.2f}%")

    # 6. Save Model and Encoders
    model_data = {
        "model": model,
        "le_degree": le_degree,
        "le_spec": le_spec,
        "le_job": le_job
    }
    
    with open("job_model.pkl", "wb") as f:
        pickle.dump(model_data, f)

if __name__ == "__main__":
    train_model()