import pytest
from main import get_prediction_logic

def test_reject_low_income_no_job():
    """TEST 1: Nasabah tidak kerja & pendapatan rendah HARUS ditolak (0)"""
    data = {
        "Gender": 1, "Age": 20, "Debt": 0, "Married": 1, 
        "BankCustomer": 1, "Industry": 1, "Ethnicity": 1, 
        "YearsEmployed": 0, "PriorDefault": 1, 
        "Employed": 0, "CreditScore": 0, 
        "DriversLicense": 0, "Citizen": 1, "ZipCode": 0, "Income": 100
    }
    prediction, prob = get_prediction_logic(data)
    
    # Harusnya probabilitas jadi 0.0 karena Guardrail
    assert prediction == 0
    assert prob == 0.0

def test_reject_high_prior_default():
    """TEST 2: Walau kaya, kalau Prior Default=1 harusnya probabilitas anjlok"""
    data = {
        "Gender": 1, "Age": 40, "Debt": 5000, "Married": 1, 
        "BankCustomer": 1, "Industry": 1, "Ethnicity": 1, 
        "YearsEmployed": 10, "PriorDefault": 1, 
        "Employed": 1, "CreditScore": 0, 
        "DriversLicense": 1, "Citizen": 1, "ZipCode": 0, "Income": 500000
    }
    prediction, prob = get_prediction_logic(data)
    
    # Karena dipotong 50%, probabilitas yang tadinya 99% harusnya jadi ~49% (Rejected)
    assert prediction == 0
    assert prob < 80.0