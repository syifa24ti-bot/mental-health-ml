# Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental (Pekerja Industri Teknologi)

Proyek Machine Learning - Syifa Nasywa Azzahra (2455301186), 3 TI E, Politeknik Caltex Riau.

Aplikasi Streamlit untuk memprediksi atribut `treatment` (Yes/No) pada dataset
Mental Health in Tech Survey (OSMI, Kaggle) menggunakan Logistic Regression dan Random Forest.

> Bukan alat diagnosis. Hasil hanya menggambarkan pola pada data survei.

## Isi repository
| File | Fungsi |
|---|---|
| `app.py` | Tampilan aplikasi (Streamlit) |
| `pipeline.py` | Cleaning, feature engineering, encoding, split, scaling, training, prediksi |
| `survey.csv` | Dataset asli dari Kaggle |
| `requirements.txt` | Daftar library yang dipasang di server |

## Menjalankan di komputer sendiri
```
pip install -r requirements.txt
streamlit run app.py
```

## Sumber data
https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey (CC BY-SA 4.0)
