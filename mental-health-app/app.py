"""
app.py - Aplikasi Streamlit
Klasifikasi Kecenderungan Mencari Perawatan Kesehatan Mental pada Pekerja Industri Teknologi
Syifa Nasywa Azzahra | 2455301186 | 3 TI E | Politeknik Caltex Riau
"""
import pandas as pd
import streamlit as st

import pipeline as pl

st.set_page_config(page_title="Prediksi Perawatan Kesehatan Mental", page_icon="🧠", layout="wide")

# ---------- terjemahan label ----------
ID = {
    "Yes": "Ya", "No": "Tidak", "Maybe": "Mungkin", "Don't know": "Tidak tahu",
    "Not sure": "Tidak yakin", "Some of them": "Sebagian",
    "Never": "Tidak pernah", "Rarely": "Jarang", "Sometimes": "Kadang-kadang", "Often": "Sering",
    "Unknown": "Tidak menjawab / tidak berlaku",
    "Very easy": "Sangat mudah", "Somewhat easy": "Cukup mudah",
    "Somewhat difficult": "Cukup sulit", "Very difficult": "Sangat sulit",
    "Male": "Laki-laki", "Female": "Perempuan", "Other": "Lainnya",
    "More than 1000": "Lebih dari 1000",
}
tr = lambda v: ID.get(v, v)


@st.cache_resource(show_spinner="Melatih model dari data survei...")
def load_bundle():
    return pl.build_bundle()


bundle = load_bundle()
clean = bundle["clean"]


def opts(col, order=None):
    vals = sorted(clean[col].unique().tolist())
    return order if order else vals


def default_index(col, options):
    mode = clean[col].mode()[0]
    return options.index(mode) if mode in options else 0


# ---------- header ----------
st.title("🧠 Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental")
st.caption("Pekerja industri teknologi · Dataset Mental Health in Tech Survey (OSMI) · "
           "Syifa Nasywa Azzahra · 2455301186 · 3 TI E · Politeknik Caltex Riau")
st.warning("**Bukan alat diagnosis.** Aplikasi ini adalah proyek pembelajaran Machine Learning yang hanya "
           "menggambarkan pola pada data survei. Hasilnya tidak boleh dipakai untuk menilai kondisi kesehatan "
           "mental seseorang atau mengambil keputusan terhadap individu.")

with st.sidebar:
    st.header("Pengaturan")
    model_name = st.radio("Model yang digunakan", ["Logistic Regression", "Random Forest"], index=0,
                          help="Logistic Regression adalah model terbaik pada evaluasi (F1-Score tertinggi).")
    st.markdown("---")
    st.caption("Model dilatih ulang dari data survei saat aplikasi dibuka, dengan langkah yang sama seperti "
               "pada notebook (cleaning, encoding, split 80:20, scaling).")

tab1, tab2, tab3 = st.tabs(["🔮 Prediksi", "📊 Performa Model", "ℹ️ Tentang Proyek"])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    st.subheader("Isi data responden")
    st.write("Jawab seperti responden survei. Nilai awal diisi dengan jawaban yang paling umum pada data.")

    with st.form("form_prediksi"):
        inputs = {}

        st.markdown("**Profil**")
        c1, c2, c3 = st.columns(3)
        inputs["Age"] = c1.number_input("Usia (tahun)", min_value=18, max_value=80, value=int(clean["Age"].median()))
        g_opts = ["Male", "Female", "Other"]
        inputs["Gender"] = c2.selectbox("Gender", g_opts, index=default_index("Gender", g_opts), format_func=tr)
        cg = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
        inputs["Country_group"] = c3.selectbox("Negara", cg, index=0, format_func=tr)

        st.markdown("**Riwayat dan kondisi**")
        c1, c2, c3 = st.columns(3)
        yn = ["No", "Yes"]
        inputs["family_history"] = c1.selectbox("Ada riwayat kesehatan mental di keluarga?", yn,
                                                index=default_index("family_history", yn), format_func=tr)
        wi = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]
        inputs["work_interfere"] = c2.selectbox(
            "Seberapa sering masalah kesehatan mental mengganggu pekerjaan?", wi,
            index=default_index("work_interfere", wi), format_func=tr,
            help="Ini fitur yang paling berpengaruh pada model (lihat tab Performa Model).")
        inputs["obs_consequence"] = c3.selectbox("Pernah melihat dampak negatif terkait kesehatan mental di tempat kerja?",
                                                 yn, index=default_index("obs_consequence", yn), format_func=tr)

        st.markdown("**Lingkungan kerja**")
        c1, c2, c3, c4 = st.columns(4)
        emp = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
        inputs["no_employees"] = c1.selectbox("Jumlah karyawan perusahaan", emp,
                                              index=default_index("no_employees", emp), format_func=tr)
        inputs["self_employed"] = c2.selectbox("Bekerja mandiri (self-employed)?", yn,
                                               index=default_index("self_employed", yn), format_func=tr)
        inputs["remote_work"] = c3.selectbox("Bekerja jarak jauh (remote)?", yn,
                                             index=default_index("remote_work", yn), format_func=tr)
        inputs["tech_company"] = c4.selectbox("Perusahaan bergerak di bidang teknologi?", yn,
                                              index=default_index("tech_company", yn), format_func=tr)

        st.markdown("**Dukungan perusahaan**")
        c1, c2, c3 = st.columns(3)
        ynd = ["Yes", "No", "Don't know"]
        inputs["benefits"] = c1.selectbox("Ada manfaat kesehatan mental?", ynd,
                                          index=default_index("benefits", ynd), format_func=tr)
        co = ["Yes", "No", "Not sure"]
        inputs["care_options"] = c2.selectbox("Tahu pilihan perawatan yang tersedia?", co,
                                              index=default_index("care_options", co), format_func=tr)
        inputs["wellness_program"] = c3.selectbox("Ada program wellness?", ynd,
                                                  index=default_index("wellness_program", ynd), format_func=tr)
        c1, c2, c3 = st.columns(3)
        inputs["seek_help"] = c1.selectbox("Ada informasi sumber bantuan?", ynd,
                                           index=default_index("seek_help", ynd), format_func=tr)
        inputs["anonymity"] = c2.selectbox("Anonimitas terjaga saat memakai layanan?", ynd,
                                           index=default_index("anonymity", ynd), format_func=tr)
        lv = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]
        inputs["leave"] = c3.selectbox("Kemudahan cuti untuk kesehatan mental", lv,
                                       index=default_index("leave", lv), format_func=tr)

        st.markdown("**Pandangan tentang keterbukaan**")
        c1, c2, c3 = st.columns(3)
        ymn = ["Yes", "No", "Maybe"]
        inputs["mental_health_consequence"] = c1.selectbox("Membicarakan kesehatan mental berdampak negatif?", ymn,
                                                           index=default_index("mental_health_consequence", ymn), format_func=tr)
        inputs["phys_health_consequence"] = c2.selectbox("Membicarakan kesehatan fisik berdampak negatif?", ymn,
                                                         index=default_index("phys_health_consequence", ymn), format_func=tr)
        ysn = ["Yes", "No", "Some of them"]
        inputs["coworkers"] = c3.selectbox("Mau membicarakan dengan rekan kerja?", ysn,
                                           index=default_index("coworkers", ysn), format_func=tr)
        c1, c2, c3 = st.columns(3)
        inputs["supervisor"] = c1.selectbox("Mau membicarakan dengan atasan?", ysn,
                                            index=default_index("supervisor", ysn), format_func=tr)
        inputs["mental_health_interview"] = c2.selectbox("Mau membahas kesehatan mental saat wawancara kerja?", ymn,
                                                         index=default_index("mental_health_interview", ymn), format_func=tr)
        inputs["phys_health_interview"] = c3.selectbox("Mau membahas kesehatan fisik saat wawancara kerja?", ymn,
                                                       index=default_index("phys_health_interview", ymn), format_func=tr)
        mvp = ["Yes", "No", "Don't know"]
        inputs["mental_vs_physical"] = st.selectbox(
            "Perusahaan memperlakukan kesehatan mental sama pentingnya dengan kesehatan fisik?", mvp,
            index=default_index("mental_vs_physical", mvp), format_func=tr)

        submitted = st.form_submit_button("Prediksi", type="primary")

    if submitted:
        proba, contrib = pl.predict_one(bundle, model_name, inputs)
        label = "Cenderung PERNAH mencari perawatan (Yes)" if proba >= 0.5 else "Cenderung BELUM pernah mencari perawatan (No)"
        st.markdown("---")
        st.subheader("Hasil prediksi")
        m1, m2 = st.columns(2)
        m1.metric("Peluang kelas Yes", f"{proba * 100:.1f}%")
        m2.metric("Peluang kelas No", f"{(1 - proba) * 100:.1f}%")
        st.progress(proba)
        (st.success if proba >= 0.5 else st.info)(f"{label} · model: {model_name}")
        st.caption("Ini adalah perkiraan berdasarkan pola pada data survei, bukan diagnosis.")

        if contrib is not None:
            with st.expander("Faktor yang paling memengaruhi hasil ini (Logistic Regression)"):
                top = contrib.head(8).sort_values()
                st.bar_chart(top)
                st.caption("Nilai positif mendorong hasil ke Yes, nilai negatif mendorong ke No. "
                           "Nama kolom adalah fitur hasil one-hot encoding, misalnya work_interfere_Often.")
        else:
            st.caption("Penjelasan per fitur hanya tersedia untuk Logistic Regression. "
                       "Untuk Random Forest lihat tab Performa Model.")

# ==================== TAB 2: PERFORMA ====================
with tab2:
    st.subheader("Perbandingan model pada data uji")
    st.write(f"Data latih {bundle['shape']['train'][0]} baris dan data uji {bundle['shape']['test'][0]} baris "
             f"(split 80:20 stratified, {bundle['shape']['train'][1]} fitur).")
    st.dataframe(bundle["metrics"].round(4))

    st.markdown("**Confusion matrix** (baris = aktual, kolom = prediksi)")
    cols = st.columns(3)
    for col, (name, cm) in zip(cols, bundle["cms"].items()):
        col.caption(name)
        col.dataframe(pd.DataFrame(cm, index=["Aktual No", "Aktual Yes"], columns=["Prediksi No", "Prediksi Yes"]))

    st.markdown("**Eksperimen tanpa fitur `work_interfere`**")
    cmp = pd.DataFrame({
        "Accuracy dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
        "Accuracy tanpa WI": bundle["no_wi"]["Accuracy"],
        "F1 dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
        "F1 tanpa WI": bundle["no_wi"]["F1-Score"],
    }).round(4)
    st.dataframe(cmp)
    st.caption("Tanpa work_interfere, performa turun cukup besar. Sebagian besar kemampuan prediksi bersumber dari "
               "fitur tersebut, sehingga hasil terbaik perlu ditafsirkan dengan hati-hati.")

    st.markdown("**Fitur paling berpengaruh**")
    a, b = st.columns(2)
    coef = bundle["coef"]
    a.caption("Logistic Regression (koefisien terbesar)")
    a.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values())
    b.caption("Random Forest (feature importance)")
    b.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values())

# ==================== TAB 3: TENTANG ====================
with tab3:
    st.subheader("Tentang proyek")
    st.markdown("""
**Tujuan.** Membangun model klasifikasi biner untuk memprediksi apakah seorang pekerja industri teknologi
pernah mencari perawatan kesehatan mental (atribut `treatment`: Yes / No).

**Data.** Mental Health in Tech Survey dari Open Sourcing Mental Illness (OSMI), tersedia di Kaggle
(1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).

**Alur.** Data Acquisition → Data Exploration → Data Cleaning → Transformation dan Feature Engineering →
Training → Prediksi → Evaluasi → Deployment.

**Model.** Logistic Regression dan Random Forest, dibandingkan dengan baseline (Dummy Classifier).

**Keterbatasan.**
- Data bersifat *self-reported*, berasal dari survei OSMI (pengisian 2014 sampai awal 2016), dan responden belum tentu mewakili seluruh pekerja industri teknologi.
- Jumlah data relatif kecil sehingga angka evaluasi dapat berubah pada pembagian data yang berbeda.
- Hubungan antaratribut tidak dapat dianggap sebagai hubungan sebab-akibat.
- Hasil model **bukan diagnosis** dan tidak digunakan untuk memberi label atau mengambil keputusan yang merugikan individu.

Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey
""")
