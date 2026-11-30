import joblib
import pandas as pd

from data_loader import get_training_data
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
from xgboost import XGBClassifier

df = get_training_data()
encoder = LabelEncoder()
df["RiskEncoded"] = encoder.fit_transform(
    df["RiskLevel"]
)

X = df[
[
    "PlannedProgress",
    "ActualProgress",
    "OpenRFI",
    "VendorDelay",
    "MaterialDelay",
    "ManpowerAvailable",
    "CostVariance"
]
]

y = df["RiskEncoded"]

X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

model = XGBClassifier(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)

print(f"Accuracy : {acc}")

joblib.dump(
    model,
    "models/xgb_model.pkl"
)

joblib.dump(
    encoder,
    "models/encoder.pkl"
)

print("Model Saved")