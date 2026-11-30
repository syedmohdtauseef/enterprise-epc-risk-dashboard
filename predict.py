import joblib
import pandas as pd

model = joblib.load(
    "models/xgb_model.pkl"
)

encoder = joblib.load(
    "models/encoder.pkl"
)


def predict_risk(
        planned,
        actual,
        rfi,
        vendor,
        material,
        manpower,
        variance
):

    df = pd.DataFrame([
        {
            "PlannedProgress": planned,
            "ActualProgress": actual,
            "OpenRFI": rfi,
            "VendorDelay": vendor,
            "MaterialDelay": material,
            "ManpowerAvailable": manpower,
            "CostVariance": variance
        }
    ])

    prediction = model.predict(df)

    probabilities = model.predict_proba(df)[0]

    risk = encoder.inverse_transform(
        prediction
    )[0]

    confidence = probabilities.max()

    return risk, confidence