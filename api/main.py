import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Load model & scaler
model = joblib.load("xgboost_credit_model.pkl")
scaler = joblib.load("scaler_credit.pkl")

class CreditData(BaseModel):
    Gender: int; Age: float; Debt: float; Married: int; BankCustomer: int
    Industry: int; Ethnicity: int; YearsEmployed: float; PriorDefault: int
    Employed: int; CreditScore: int; DriversLicense: int; Citizen: int
    ZipCode: int; Income: int

def get_prediction_logic(data_dict):
    """Fungsi pusat untuk logika AI + Guardrails"""
    input_df = pd.DataFrame([data_dict])
    input_scaled = scaler.transform(input_df)
    
    # 1. Ambil probabilitas asli dari AI
    raw_prob = model.predict_proba(input_scaled)[0][1]
    final_prob = raw_prob
    
    # 2. GUARDRAILS (Hajar Bias)
    # Aturan A: Penalti keras untuk Prior Default (Pernah Gagal Bayar)
    if data_dict['PriorDefault'] == 1:
        final_prob -= 0.50  # Potong 50%
    
    # Aturan B: Hard Reject untuk yang tidak kerja & gaji kecil
    if data_dict['Employed'] == 0 and data_dict['Income'] < 2000:
        final_prob = 0.0

    # 3. FINAL DECISION
    threshold = 0.70
    # Pastikan probabilitas tidak negatif
    final_prob = max(0, final_prob)
    prediction = 1 if final_prob >= threshold else 0
    
    return prediction, round(float(final_prob) * 100, 2)

@app.post("/predict")
def predict(data: CreditData):
    prediction, prob = get_prediction_logic(data.dict())
    return {
        "approved": prediction,
        "probability_of_approval": prob,
        "status": "Approved" if prediction == 1 else "Rejected"
    }