import streamlit as st
import requests

st.set_page_config(page_title="AI Loan Automation", layout="wide")

st.title("🏦 Automated Loan Processing System")
st.markdown("""
Sistem ini menggunakan **XGBoost AI** dengan lapisan **Otomasi Bisnis (Guardrails)** untuk memastikan keputusan kredit yang aman dan logis.
""")

# Sidebar untuk informasi sistem
st.sidebar.header("System Status")
st.sidebar.info("✅ API Connection: Active")
st.sidebar.info("🛡️ Guardrails: Enabled")

with st.form("loan_form"):
    st.subheader("Form Pengajuan Nasabah")
    c1, c2, c3 = st.columns(3)
    
    with c1:
        age = st.number_input("Usia", min_value=18, max_value=100, value=25)
        income = st.number_input("Pendapatan Tahunan ($)", min_value=0, value=5000)
        debt = st.number_input("Total Hutang ($)", min_value=0.0, value=0.0)
        
    with c2:
        employed = st.selectbox("Status Kerja", [1, 0], format_func=lambda x: "Bekerja" if x==1 else "Tidak Bekerja")
        years_employed = st.number_input("Lama Bekerja (Tahun)", min_value=0.0, value=1.0)
        prior_default = st.selectbox("Pernah Gagal Bayar?", [0, 1], format_func=lambda x: "Tidak" if x==0 else "Ya")
        
    with c3:
        score = st.number_input("Credit Score", min_value=0, value=0)
        license = st.selectbox("Punya SIM?", [1, 0], format_func=lambda x: "Ya" if x==1 else "Tidak")
        bank_customer = st.selectbox("Nasabah Bank Ini?", [1, 0], format_func=lambda x: "Ya" if x==1 else "Tidak")

    submitted = st.form_submit_button("Proses Pengajuan Otomatis")

if submitted:
    # Payload lengkap 15 kolom sesuai spesifikasi API
    payload = {
        "Gender": 1, "Age": age, "Debt": debt, "Married": 1, 
        "BankCustomer": bank_customer, "Industry": 1, "Ethnicity": 1, 
        "YearsEmployed": years_employed, "PriorDefault": prior_default, 
        "Employed": employed, "CreditScore": score, 
        "DriversLicense": license, "Citizen": 1, "ZipCode": 0, "Income": income
    }
    
    try:
        # Panggil API
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        res = response.json()
        
        st.divider()
        
        # Tampilan Hasil Berdasarkan Status
        col_res1, col_res2 = st.columns([1, 2])
        
        with col_res1:
            if res['status'] == "Approved":
                st.success(f"### STATUS: {res['status']}")
            elif res['status'] == "Pending for Review":
                st.warning(f"### STATUS: {res['status']}")
            else:
                st.error(f"### STATUS: {res['status']}")
        
        with col_res2:
            st.metric("Probability of Approval", f"{res['probability_of_approval']}%")
            st.write(f"**Tipe Keputusan:** {res['decision_type']}")
            st.write(f"**Alasan:** {res['reason']}")

    except Exception as e:
        st.error("Gagal terhubung ke API. Pastikan server FastAPI sudah dijalankan (Uvicorn).")