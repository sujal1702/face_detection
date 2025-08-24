import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os

# Load CSV
csv_path = "D:/face_detection/face_detection/dataset/student_info.csv"
data = pd.read_csv(csv_path)

# Encode gender labels (Male=1, Female=0)
label_encoder = LabelEncoder()
data['Gender'] = label_encoder.fit_transform(data['Gender'])  # Male=1, Female=0

# ✅ Feature columns: now includes Attendance
X = data[['Maths', 'Science', 'English', 'Attendance']]
y = data['Gender']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Logistic Regression model
model = LogisticRegression()
model.fit(X_train, y_train)

# Save the trained model
model_path = "D:/face_detection/face_detection/ml_model/gender_model.pkl"
os.makedirs(os.path.dirname(model_path), exist_ok=True)
joblib.dump(model, model_path)

print(f"[INFO] Model trained and saved at: {model_path}")
