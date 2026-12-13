"""
app.py - Aplikasi Streamlit
Klasifikasi Kecenderungan Mencari Perawatan Kesehatan Mental pada Pekerja Industri Teknologi
Syifa Nasywa Azzahra | 2455301186 | 3 TI E | Politeknik Caltex Riau
"""
import pandas as pd
import streamlit as st

import pipeline as pl

st.set_page_config(
    page_title="Prediksi Perawatan Kesehatan Mental",
    page_icon="🧠",
    layout="wide",
)

# ---------- gaya visual (nuansa pink & hijau lembut) ----------
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 3rem;
            max-width: 1160px;
        }
        .hero-card {
            background: linear-gradient(135deg, #fff5f8 0%, #f3fbf7 100%);
            border: 1px solid #f4cad8;
            border-left: 5px solid #d9487d;
            border-radius: 16px;
            padding: 1.35rem 1.5rem;
            margin-bottom: 1rem;
        }
        .hero-title {
            font-size: 1.65rem;
            font-weight: 700;
            color: #1f2937;
            margin: 0 0 0.35rem 0;
            line-height: 1.25;
        }
        .hero-sub {
            font-size: 0.88rem;
            color: #4b5563;
            margin: 0 0 0.85rem 0;
        }
        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-bottom: 0.9rem;
        }
        .pill-pink {
            background-color: #ffe4ee;
            color: #9d174d;
            border: 1px solid #fbcfe8;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
        }
        .pill-green {
            background-color: #dcfce7;
            color: #166534;
            border: 1px solid #bbf7d0;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
        }
        .section-label {
            font-size: 0.98rem;
            font-weight: 700;
            color: #166534;
            margin-bottom: 0.65rem;
            padding-bottom: 0.35rem;
            border-bottom: 1px solid #fce7f3;
        }
        div[data-testid="stForm"] > div[data-testid="stVerticalBlock"] {
            gap: 0.95rem;
        }
        div[data-testid="stTabs"] button[role="tab"] {
            font-weight: 600;
            padding-top: 0.55rem;
            padding-bottom: 0.55rem;
        }
        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            color: #be185d;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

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
st.markdown(
    """
    <div class="hero-card">
        <div class="pill-row">
            <span class="pill-pink">Mental Health in Tech · OSMI</span>
            <span class="pill-green">Klasifikasi Machine Learning</span>
        </div>
        <h1 class="hero-title">🧠 Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <p class="hero-sub">
            Pekerja industri teknologi · Syifa Nasywa Azzahra · 2455301186 · 3 TI E · Politeknik Caltex Riau
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.info(
    "**Bukan alat diagnosis.** Aplikasi pembelajaran machine learning ini menggambarkan pola pada data survei. "
    "Hasilnya tidak boleh digunakan untuk menilai kondisi atau mengambil keputusan terhadap individu.",
    icon=":material/info:",
)

with st.sidebar:
    st.header("Pengaturan", icon=":material/tune:")
    model_name = st.radio(
        "Model yang digunakan",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression adalah model terbaik pada evaluasi (F1-Score tertinggi).",
    )
    st.divider()
    st.caption(
        "Model dilatih ulang dari data survei saat aplikasi dibuka, dengan langkah yang sama seperti "
        "pada notebook (cleaning, encoding, split 80:20, scaling)."
    )

tab1, tab2, tab3 = st.tabs([
    ":material/online_prediction: Prediksi",
    ":material/analytics: Performa model",
    ":material/info: Tentang proyek",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    st.markdown("### Isi Data Responden")
    st.caption("Nilai awal mengikuti jawaban yang paling umum pada data survei. Sesuaikan sesuai profil yang ingin diuji.")

    with st.form("form_prediksi", border=False):
        inputs = {}

        with st.container(border=True):
            st.markdown('<div class="section-label">1. Profil & Riwayat Utama</div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3, gap="medium")
            inputs["Age"] = c1.number_input(
                "Usia (tahun)", min_value=18, max_value=80, value=int(clean["Age"].median())
            )
            g_opts = ["Male", "Female", "Other"]
            inputs["Gender"] = c2.selectbox(
                "Gender", g_opts, index=default_index("Gender", g_opts), format_func=tr
            )
            cg = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
            inputs["Country_group"] = c3.selectbox("Negara", cg, index=0, format_func=tr)

            st.write("")
            r1, r2, r3 = st.columns(3, gap="medium")
            yn = ["No", "Yes"]
            inputs["family_history"] = r1.selectbox(
                "Riwayat kesehatan mental di keluarga?",
                yn,
                index=default_index("family_history", yn),
                format_func=tr,
            )
            wi = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]
            inputs["work_interfere"] = r2.selectbox(
                "Seberapa sering mengganggu pekerjaan?",
                wi,
                index=default_index("work_interfere", wi),
                format_func=tr,
                help="Ini fitur yang paling berpengaruh pada model (lihat tab Performa Model).",
            )
            inputs["obs_consequence"] = r3.selectbox(
                "Melihat dampak negatif di tempat kerja?",
                yn,
                index=default_index("obs_consequence", yn),
                format_func=tr,
            )

        with st.expander("2. Lingkungan & Dukungan Perusahaan", expanded=False):
            e1, e2, e3 = st.columns(3, gap="medium")
            emp = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            inputs["no_employees"] = e1.selectbox(
                "Jumlah karyawan perusahaan",
                emp,
                index=default_index("no_employees", emp),
                format_func=tr,
            )
            inputs["self_employed"] = e2.selectbox(
                "Bekerja mandiri (self-employed)?",
                yn,
                index=default_index("self_employed", yn),
                format_func=tr,
            )
            inputs["remote_work"] = e3.selectbox(
                "Bekerja jarak jauh (remote)?",
                yn,
                index=default_index("remote_work", yn),
                format_func=tr,
            )

            e4, e5, e6 = st.columns(3, gap="medium")
            inputs["tech_company"] = e4.selectbox(
                "Perusahaan bergerak di bidang teknologi?",
                yn,
                index=default_index("tech_company", yn),
                format_func=tr,
            )
            ynd = ["Yes", "No", "Don't know"]
            inputs["benefits"] = e5.selectbox(
                "Ada manfaat kesehatan mental?",
                ynd,
                index=default_index("benefits", ynd),
                format_func=tr,
            )
            co = ["Yes", "No", "Not sure"]
            inputs["care_options"] = e6.selectbox(
                "Tahu pilihan perawatan yang tersedia?",
                co,
                index=default_index("care_options", co),
                format_func=tr,
            )

            e7, e8, e9 = st.columns(3, gap="medium")
            inputs["wellness_program"] = e7.selectbox(
                "Ada program wellness?",
                ynd,
                index=default_index("wellness_program", ynd),
                format_func=tr,
            )
            inputs["seek_help"] = e8.selectbox(
                "Ada informasi sumber bantuan?",
                ynd,
                index=default_index("seek_help", ynd),
                format_func=tr,
            )
            inputs["anonymity"] = e9.selectbox(
                "Anonimitas terjaga saat memakai layanan?",
                ynd,
                index=default_index("anonymity", ynd),
                format_func=tr,
            )

            lv = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]
            inputs["leave"] = st.selectbox(
                "Kemudahan cuti untuk kesehatan mental",
                lv,
                index=default_index("leave", lv),
                format_func=tr,
            )

        with st.expander("3. Pandangan tentang Keterbukaan", expanded=False):
            o1, o2, o3 = st.columns(3, gap="medium")
            ymn = ["Yes", "No", "Maybe"]
            inputs["mental_health_consequence"] = o1.selectbox(
                "Membahas kesehatan mental berdampak negatif?",
                ymn,
                index=default_index("mental_health_consequence", ymn),
                format_func=tr,
            )
            inputs["phys_health_consequence"] = o2.selectbox(
                "Membahas kesehatan fisik berdampak negatif?",
                ymn,
                index=default_index("phys_health_consequence", ymn),
                format_func=tr,
            )
            ysn = ["Yes", "No", "Some of them"]
            inputs["coworkers"] = o3.selectbox(
                "Mau membicarakan dengan rekan kerja?",
                ysn,
                index=default_index("coworkers", ysn),
                format_func=tr,
            )

            o4, o5, o6 = st.columns(3, gap="medium")
            inputs["supervisor"] = o4.selectbox(
                "Mau membicarakan dengan atasan?",
                ysn,
                index=default_index("supervisor", ysn),
                format_func=tr,
            )
            inputs["mental_health_interview"] = o5.selectbox(
                "Membahas kesehatan mental saat wawancara?",
                ymn,
                index=default_index("mental_health_interview", ymn),
                format_func=tr,
            )
            inputs["phys_health_interview"] = o6.selectbox(
                "Membahas kesehatan fisik saat wawancara?",
                ymn,
                index=default_index("phys_health_interview", ymn),
                format_func=tr,
            )

            mvp = ["Yes", "No", "Don't know"]
            inputs["mental_vs_physical"] = st.selectbox(
                "Perusahaan memperlakukan kesehatan mental sama pentingnya dengan kesehatan fisik?",
                mvp,
                index=default_index("mental_vs_physical", mvp),
                format_func=tr,
            )

        submitted = st.form_submit_button("Jalankan Prediksi", type="primary", use_container_width=True)

    if submitted:
        proba, contrib = pl.predict_one(bundle, model_name, inputs)
        label = (
            "Cenderung PERNAH mencari perawatan (Yes)"
            if proba >= 0.5
            else "Cenderung BELUM pernah mencari perawatan (No)"
        )
        st.write("")
        with st.container(border=True):
            st.markdown('<div class="section-label">Hasil Prediksi</div>', unsafe_allow_html=True)
            m1, m2 = st.columns(2, gap="medium")
            m1.metric("Peluang kelas Yes", f"{proba * 100:.1f}%", border=True)
            m2.metric("Peluang kelas No", f"{(1 - proba) * 100:.1f}%", border=True)
            st.progress(float(proba))
            (st.success if proba >= 0.5 else st.info)(f"{label} · Model: {model_name}")
            st.caption("Ini adalah perkiraan berdasarkan pola pada data survei, bukan diagnosis.")

            if contrib is not None:
                with st.expander(
                    "Faktor yang paling memengaruhi hasil ini (Logistic Regression)",
                    icon=":material/insights:",
                ):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(
                        top,
                        alt="Faktor survei yang paling memengaruhi hasil prediksi individu",
                    )
                    st.caption(
                        "Nilai positif mendorong hasil ke Yes, nilai negatif mendorong ke No. "
                        "Nama kolom adalah fitur hasil one-hot encoding, misalnya work_interfere_Often."
                    )
            else:
                st.caption(
                    "Penjelasan per fitur hanya tersedia untuk Logistic Regression. "
                    "Untuk Random Forest lihat tab Performa model."
                )

# ==================== TAB 2: PERFORMA ====================
with tab2:
    st.markdown("### Performa Model")
    st.caption("Evaluasi dilakukan pada data uji yang tidak digunakan saat pelatihan.")

    with st.container(border=True):
        st.markdown('<div class="section-label">Ringkasan Data & Metrik Evaluasi</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3, gap="medium")
        c1.metric("Data latih", f"{bundle['shape']['train'][0]:,}", border=True)
        c2.metric("Data uji", f"{bundle['shape']['test'][0]:,}", border=True)
        c3.metric("Fitur", f"{bundle['shape']['train'][1]:,}", border=True)
        st.write("")
        st.dataframe(
            bundle["metrics"].round(4),
            use_container_width=True,
            alt="Metrik evaluasi untuk baseline, Logistic Regression, dan Random Forest",
        )

    with st.container(border=True):
        st.markdown('<div class="section-label">Confusion Matrix (Baris = Aktual, Kolom = Prediksi)</div>', unsafe_allow_html=True)
        cols = st.columns(3, gap="medium")
        for col, (name, cm) in zip(cols, bundle["cms"].items()):
            with col:
                st.caption(f"**{name}**")
                st.dataframe(
                    pd.DataFrame(
                        cm,
                        index=["Aktual No", "Aktual Yes"],
                        columns=["Prediksi No", "Prediksi Yes"],
                    ),
                    use_container_width=True,
                    alt=f"Jumlah prediksi benar dan salah untuk model {name}",
                )

    with st.container(border=True):
        st.markdown('<div class="section-label">Eksperimen Tanpa Fitur `work_interfere`</div>', unsafe_allow_html=True)
        cmp = pd.DataFrame({
            "Accuracy dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Accuracy tanpa WI": bundle["no_wi"]["Accuracy"],
            "F1 dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 tanpa WI": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(
            cmp,
            use_container_width=True,
            alt="Perbandingan Accuracy dan F1-Score dengan dan tanpa fitur work_interfere",
        )
        st.caption(
            "Tanpa work_interfere, performa turun cukup besar. Sebagian besar kemampuan prediksi "
            "bersumber dari fitur tersebut, sehingga hasil terbaik perlu ditafsirkan dengan hati-hati."
        )

    with st.container(border=True):
        st.markdown('<div class="section-label">Fitur Paling Berpengaruh</div>', unsafe_allow_html=True)
        a, b = st.columns(2, gap="medium")
        coef = bundle["coef"]
        with a:
            st.caption("Logistic Regression · Koefisien terbesar")
            st.bar_chart(
                coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(),
                alt="Koefisien sepuluh fitur paling berpengaruh pada Logistic Regression",
            )
        with b:
            st.caption("Random Forest · Feature importance")
            st.bar_chart(
                bundle["imp"].sort_values(ascending=False).head(10).sort_values(),
                alt="Kepentingan sepuluh fitur teratas pada Random Forest",
            )

# ==================== TAB 3: TENTANG ====================
with tab3:
    with st.container(border=True):
        st.markdown('<div class="section-label">Tentang Proyek</div>', unsafe_allow_html=True)
        st.markdown(
            """
            **Tujuan.** Membangun model klasifikasi biner untuk memprediksi apakah seorang pekerja industri teknologi
            pernah mencari perawatan kesehatan mental (atribut `treatment`: Yes / No).

            **Data.** Mental Health in Tech Survey dari Open Sourcing Mental Illness (OSMI), tersedia di Kaggle
            (1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).

            **Alur.** Data Acquisition → Data Exploration → Data Cleaning → Transformation dan Feature Engineering →
            Training → Prediksi → Evaluasi → Deployment.

            **Model.** Logistic Regression dan Random Forest, dibandingkan dengan baseline (Dummy Classifier).
            """
        )
        st.divider()
        st.markdown("**Keterbatasan**")
        st.markdown(
            """
            - Data bersifat *self-reported*, berasal dari survei OSMI (pengisian 2014 sampai awal 2016), dan responden belum tentu mewakili seluruh pekerja industri teknologi.
            - Jumlah data relatif kecil sehingga angka evaluasi dapat berubah pada pembagian data yang berbeda.
            - Hubungan antaratribut tidak dapat dianggap sebagai hubungan sebab-akibat.
            - Hasil model **bukan diagnosis** dan tidak digunakan untuk memberi label atau mengambil keputusan yang merugikan individu.
            """
        )
        st.caption("Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")