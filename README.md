# 🏦 Automated Loan Decision System with AI Guardrails

Project ini adalah sistem pengambilan keputusan kredit otomatis menggunakan algoritma **XGBoost**. Keunggulan utama sistem ini adalah penggabungan antara **Machine Learning** dengan **Business Logic (Guardrails)** untuk memastikan keputusan yang diambil tetap logis dan aman.

## 🚀 Fitur Utama
- **AI-Driven Prediction**: Menggunakan model XGBoost yang dilatih dengan dataset kartu kredit.
- **Inference Guardrails**: Logika tambahan untuk memotong probabilitas kelulusan sebesar 50% jika nasabah memiliki riwayat gagal bayar (*Prior Default*).
- **Automated Testing**: Validasi logika bisnis menggunakan `pytest` untuk memastikan sistem tidak "silau" oleh pendapatan tinggi.
- **Modern UI**: Dashboard interaktif menggunakan Streamlit.

## 🛠️ Arsitektur Sistem
Sistem dibagi menjadi dua layanan utama:
1. **API (FastAPI)**: Menjalankan model AI dan logika Guardrails.
2. **Dashboard (Streamlit)**: Antarmuka pengguna untuk input data nasabah.

## 🏃 Cara Menjalankan (Secara Lokal)

### 1. Persiapan
Pastikan Anda sudah menginstal library yang dibutuhkan:
```bash
pip install -r requirements.txt
```
### 2. Jalankan API
```bash
cd api
uvicorn main:app --reload
```
### 3. Jalankan Dashboard
Buka terminal baru, lalu:

```bash
cd dashboard
streamlit run app_ui.py
```
## 🧪 Skenario Pengujian Logic

Sistem ini telah dikalibrasi dengan **Threshold 70%** dan dilengkapi dengan *Guardrails* manual untuk menangani kasus anomali. Berikut adalah hasil pengujian skenario utama:

| Nama Skenario | Profil Nasabah | Input Kunci | Hasil AI (Probabilitas) | Status Akhir |
| :--- | :--- | :--- | :--- | :--- |
| **Si Kaya Nakal** | Pendapatan sangat tinggi, tapi punya riwayat buruk. | `PriorDefault: Ya`, `Income: 500.000` | **49%** (Kena Guardrail) | ❌ **Rejected** |
| **Pekerja Jujur** | Pendapatan menengah, riwayat keuangan bersih. | `PriorDefault: Tidak`, `Income: 5.000` | **72%** (Lolos Threshold) | ✅ **Approved** |

### Penjelasan Logika Guardrail:
Sistem secara otomatis memotong probabilitas kelulusan sebesar **50%** jika fitur `PriorDefault` bernilai **Ya**. Hal ini memastikan bahwa karakter (riwayat pembayaran) memiliki bobot yang lebih tinggi daripada sekadar angka pendapatan.

🐳 Docker Support
Project ini sudah dilengkapi dengan Dockerfile dan docker-compose.yml untuk deployment menggunakan kontainer.

```bash
docker-compose up --build