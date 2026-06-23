from sklearn.metrics import accuracy_score
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv(
    "data/WA_Fn-UseC_-HR-Employee-Attrition.csv"
)

# Keep required columns
df = df[
    [
        "Age",
        "MonthlyIncome",
        "OverTime",
        "JobSatisfaction",
        "Attrition"
    ]
]

# Encode OverTime
df["OverTime"] = df["OverTime"].map({
    "Yes": 1,
    "No": 0
})

# Encode target
df["Attrition"] = df["Attrition"].map({
    "Yes": 1,
    "No": 0
})

# Features and target
X = df[
    [
        "Age",
        "MonthlyIncome",
        "OverTime",
        "JobSatisfaction"
    ]
]

y = df["Attrition"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Random Forest Model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=5,
    class_weight="balanced",
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Predict on test data
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(
    y_test,
    y_pred
)

print(
    "Model Accuracy:",
    round(accuracy * 100, 2),
    "%"
)

# Save model
joblib.dump(
    model,
    "model/model.pkl"
)

print("Model trained successfully!")