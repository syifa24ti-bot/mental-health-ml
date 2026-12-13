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
    initial_sidebar_state="expanded",
)

# ---------- GAYA SEDERHANA: PINK & HIJAU LEMBUT, TIDAK BERLEBIHAN ----------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #f7f9f8;
        }
        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 3rem;
            max-width: 1020px;
        }
        .header-box {
            background-color: #ffffff;
            border: 1px solid #e5e7eb;
            border-top: 4px solid #db2777;
            border-radius: 12px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1rem;
        }
        .header-kicker {
            display: inline-block;
            background-color: #ecfdf5;
            color: #065f46;
            border: 1px solid #a7f3d0;
            border-radius: 999px;
            padding: 0.15rem 0.65rem;
            font-size: 0.75rem;
            font-weight: 600;
            margin-bottom: 0.45rem;
        }
        .header-title {
            font-size: 1.5rem;
            font-weight: 700;
            color: #111827;
            margin: 0 0 0.3rem 0;
        }
        .header-sub {
            font-size: 0.85rem;
            color: #4b5563;
            margin: 0;
        }
        .step-strip {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.5rem;
            margin-bottom: 1rem;
        }
        .step-card {
            background-color: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 10px;
            padding: 0.6rem 0.85rem;
            font-size: 0.84rem;
            color: #6b7280;
            transition: all 0.2s ease;
        }
        .step-card.active {
            background-color: #fdf2f8;
            border-color: #f472b6;
            color: #9d174d;
            font-weight: 600;
        }
        .step-card.done {
            background-color: #ecfdf5;
            border-color: #6ee7b7;
            color: #065f46;
            font-weight: 600;
        }
        .part-title {
            font-size: 0.96rem;
            font-weight: 700;
            color: #9d174d;
            margin: 0 0 0.75rem 0;
        }
        .part-title.green {
            color: #065f46;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff !important;
            border: 1px solid #e5e7eb !important;
            border-radius: 12px !important;
            padding: 0.95rem 1.15rem !important;
            margin-bottom: 0.85rem;
            transition: border-color 0.2s ease;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            border-color: #f9a8d4 !important;
        }
        .stButton > button {
            border-radius: 8px !important;
            font-weight: 600 !important;
            transition: transform 0.15s ease, background-color 0.15s ease !important;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
        }
        .stButton > button[kind="primary"] {
            background-color: #db2777 !important;
            border-color: #db2777 !important;
            color: #ffffff !important;
        }
        .stButton > button[kind="primary"]:hover {
            background-color: #be185d !important;
            border-color: #be185d !important;
        }
        .result-panel {
            border-radius: 12px;
            padding: 1.15rem 1.35rem;
            margin-top: 0.75rem;
            border: 1px solid;
        }
        .result-yes {
            background-color: #fdf2f8;
            border-color: #f9a8d4;
        }
        .result-no {
            background-color: #ecfdf5;
            border-color: #6ee7b7;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- TERJEMAHAN LABEL ----------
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


def default_val(col, fallback):
    modes = clean[col].mode()
    return modes[0] if len(modes) > 0 else fallback


# ---------- STATE ----------
if "form_inputs" not in st.session_state:
    st.session_state.form_inputs = {
        "Age": int(clean["Age"].median()) if "Age" in clean.columns else 30,
        "Gender": default_val("Gender", "Male"),
        "Country_group": "United States",
        "family_history": default_val("family_history", "No"),
        "work_interfere": default_val("work_interfere", "Sometimes"),
        "obs_consequence": default_val("obs_consequence", "No"),
        "no_employees": default_val("no_employees", "26-100"),
        "self_employed": default_val("self_employed", "No"),
        "remote_work": default_val("remote_work", "No"),
        "tech_company": default_val("tech_company", "Yes"),
        "benefits": default_val("benefits", "Yes"),
        "care_options": default_val("care_options", "Not sure"),
        "wellness_program": default_val("wellness_program", "No"),
        "seek_help": default_val("seek_help", "No"),
        "anonymity": default_val("anonymity", "Don't know"),
        "leave": default_val("leave", "Somewhat easy"),
        "mental_health_consequence": default_val("mental_health_consequence", "Maybe"),
        "phys_health_consequence": default_val("phys_health_consequence", "No"),
        "coworkers": default_val("coworkers", "Some of them"),
        "supervisor": default_val("supervisor", "Yes"),
        "mental_health_interview": default_val("mental_health_interview", "No"),
        "phys_health_interview": default_val("phys_health_interview", "Maybe"),
        "mental_vs_physical": default_val("mental_vs_physical", "Don't know"),
    }

if "wizard_step" not in st.session_state:
    st.session_state.wizard_step = 1

if "pred_result" not in st.session_state:
    st.session_state.pred_result = None


def safe_index(options, value):
    return options.index(value) if value in options else 0


# ---------- HEADER ----------
st.markdown(
    """
    <div class="header-box">
        <span class="header-kicker">OSMI Tech Survey</span>
        <h1 class="header-title">Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <p class="header-sub">
            Pekerja industri teknologi · Syifa Nasywa Azzahra · 2455301186 · 3 TI E · Politeknik Caltex Riau
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Catatan: Bukan alat diagnosis", expanded=False):
    st.write(
        "Aplikasi pembelajaran machine learning ini menggambarkan pola pada data survei. "
        "Hasilnya tidak boleh digunakan untuk menilai kondisi atau mengambil keputusan terhadap individu."
    )

# ---------- SIDEBAR ----------
with st.sidebar:
    st.subheader("Pengaturan")
    model_name = st.radio(
        "Model yang digunakan",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression adalah model terbaik pada evaluasi (F1-Score tertinggi).",
    )
    if st.button("Reset isian", use_container_width=True):
        st.session_state.wizard_step = 1
        st.session_state.pred_result = None
        st.rerun()
    st.divider()
    st.caption(
        "Model dilatih ulang dari data survei saat aplikasi dibuka, dengan langkah yang sama seperti "
        "pada notebook (cleaning, encoding, split 80:20, scaling)."
    )

# ---------- TAB UTAMA ----------
tab1, tab2, tab3 = st.tabs([
    "Prediksi",
    "Performa model",
    "Tentang proyek",
])

# ==================== TAB 1: PREDIKSI ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    def s_cls(n):
        if step == n:
            return "step-card active"
        if step > n:
            return "step-card done"
        return "step-card"

    st.markdown(
        f"""
        <div class="step-strip">
            <div class="{s_cls(1)}">1. Profil &amp; Riwayat</div>
            <div class="{s_cls(2)}">2. Lingkungan &amp; Dukungan</div>
            <div class="{s_cls(3)}">3. Keterbukaan &amp; Hasil</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    yn_opts = ["No", "Yes"]
    ynd_opts = ["Yes", "No", "Don't know"]
    ymn_opts = ["Yes", "No", "Maybe"]
    ysn_opts = ["Yes", "No", "Some of them"]

    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="part-title">Profil Responden</div>', unsafe_allow_html=True)
            g_opts = ["Male", "Female", "Other"]
            cg_opts = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
            wi_opts = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]

            c1, c2, c3 = st.columns(3, gap="medium")
            fi["Age"] = c1.number_input(
                "Usia (tahun)",
                min_value=18,
                max_value=80,
                value=int(fi["Age"]) if 18 <= int(fi["Age"]) <= 80 else 30,
            )
            fi["Gender"] = c2.selectbox("Gender", g_opts, index=safe_index(g_opts, fi["Gender"]), format_func=tr)
            fi["Country_group"] = c3.selectbox("Negara", cg_opts, index=safe_index(cg_opts, fi["Country_group"]), format_func=tr)

            st.markdown('<div class="part-title green" style="margin-top:1rem;">Riwayat &amp; Kondisi</div>', unsafe_allow_html=True)
            r1, r2, r3 = st.columns(3, gap="medium")
            fi["family_history"] = r1.selectbox(
                "Ada riwayat kesehatan mental di keluarga?",
                yn_opts,
                index=safe_index(yn_opts, fi["family_history"]),
                format_func=tr,
            )
            fi["work_interfere"] = r2.selectbox(
                "Seberapa sering masalah kesehatan mental mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Ini fitur yang paling berpengaruh pada model (lihat tab Performa model).",
            )
            fi["obs_consequence"] = r3.selectbox(
                "Pernah melihat dampak negatif terkait kesehatan mental di tempat kerja?",
                yn_opts,
                index=safe_index(yn_opts, fi["obs_consequence"]),
                format_func=tr,
            )

        _, next_c = st.columns([3, 1])
        if next_c.button("Lanjut", type="primary", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()

    elif step == 2:
        with st.container(border=True):
            st.markdown('<div class="part-title green">Lingkungan &amp; Dukungan Perusahaan</div>', unsafe_allow_html=True)
            emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            co_opts = ["Yes", "No", "Not sure"]
            lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]

            e1, e2, e3 = st.columns(3, gap="medium")
            fi["no_employees"] = e1.selectbox("Jumlah karyawan perusahaan", emp_opts, index=safe_index(emp_opts, fi["no_employees"]), format_func=tr)
            fi["self_employed"] = e2.selectbox("Bekerja mandiri (self-employed)?", yn_opts, index=safe_index(yn_opts, fi["self_employed"]), format_func=tr)
            fi["remote_work"] = e3.selectbox("Bekerja jarak jauh (remote)?", yn_opts, index=safe_index(yn_opts, fi["remote_work"]), format_func=tr)

            e4, e5, e6 = st.columns(3, gap="medium")
            fi["tech_company"] = e4.selectbox("Perusahaan bergerak di bidang teknologi?", yn_opts, index=safe_index(yn_opts, fi["tech_company"]), format_func=tr)
            fi["benefits"] = e5.selectbox("Ada manfaat kesehatan mental?", ynd_opts, index=safe_index(ynd_opts, fi["benefits"]), format_func=tr)
            fi["care_options"] = e6.selectbox("Tahu pilihan perawatan yang tersedia?", co_opts, index=safe_index(co_opts, fi["care_options"]), format_func=tr)

            e7, e8, e9 = st.columns(3, gap="medium")
            fi["wellness_program"] = e7.selectbox("Ada program wellness?", ynd_opts, index=safe_index(ynd_opts, fi["wellness_program"]), format_func=tr)
            fi["seek_help"] = e8.selectbox("Ada informasi sumber bantuan?", ynd_opts, index=safe_index(ynd_opts, fi["seek_help"]), format_func=tr)
            fi["anonymity"] = e9.selectbox("Anonimitas terjaga saat memakai layanan?", ynd_opts, index=safe_index(ynd_opts, fi["anonymity"]), format_func=tr)

            fi["leave"] = st.selectbox("Kemudahan cuti untuk kesehatan mental", lv_opts, index=safe_index(lv_opts, fi["leave"]), format_func=tr)

        back_c, _, next_c = st.columns([1, 2, 1])
        if back_c.button("Kembali", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()
        if next_c.button("Lanjut", type="primary", use_container_width=True):
            st.session_state.wizard_step = 3
            st.rerun()

    else:
        with st.container(border=True):
            st.markdown('<div class="part-title">Pandangan tentang Keterbukaan</div>', unsafe_allow_html=True)
            mvp_opts = ["Yes", "No", "Don't know"]

            o1, o2, o3 = st.columns(3, gap="medium")
            fi["mental_health_consequence"] = o1.selectbox("Membicarakan kesehatan mental berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_consequence"]), format_func=tr)
            fi["phys_health_consequence"] = o2.selectbox("Membicarakan kesehatan fisik berdampak negatif?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_consequence"]), format_func=tr)
            fi["coworkers"] = o3.selectbox("Mau membicarakan dengan rekan kerja?", ysn_opts, index=safe_index(ysn_opts, fi["coworkers"]), format_func=tr)

            o4, o5, o6 = st.columns(3, gap="medium")
            fi["supervisor"] = o4.selectbox("Mau membicarakan dengan atasan?", ysn_opts, index=safe_index(ysn_opts, fi["supervisor"]), format_func=tr)
            fi["mental_health_interview"] = o5.selectbox("Mau membahas kesehatan mental saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_interview"]), format_func=tr)
            fi["phys_health_interview"] = o6.selectbox("Mau membahas kesehatan fisik saat wawancara kerja?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_interview"]), format_func=tr)

            fi["mental_vs_physical"] = st.selectbox(
                "Perusahaan memperlakukan kesehatan mental sama pentingnya dengan kesehatan fisik?",
                mvp_opts,
                index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                format_func=tr,
            )

        back_c, _, pred_c = st.columns([1, 1.4, 1.6])
        if back_c.button("Kembali", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()
        if pred_c.button("Prediksi", type="primary", use_container_width=True):
            proba, contrib = pl.predict_one(bundle, model_name, dict(fi))
            st.session_state.pred_result = {
                "proba": float(proba),
                "contrib": contrib,
                "model_name": model_name,
            }

        if st.session_state.pred_result is not None:
            res = st.session_state.pred_result
            proba = res["proba"]
            contrib = res["contrib"]
            used_model = res["model_name"]
            is_yes = proba >= 0.5

            p_cls = "result-yes" if is_yes else "result-no"
            t_col = "#9d174d" if is_yes else "#065f46"
            kesimpulan = (
                "Cenderung PERNAH mencari perawatan (Yes)"
                if is_yes
                else "Cenderung BELUM pernah mencari perawatan (No)"
            )

            st.markdown(
                f"""
                <div class="result-panel {p_cls}">
                    <div style="font-size:0.75rem;font-weight:700;color:{t_col};margin-bottom:0.2rem;">
                        HASIL PREDIKSI · {used_model.upper()}
                    </div>
                    <div style="font-size:1.15rem;font-weight:700;color:#111827;margin-bottom:0.75rem;">
                        {kesimpulan}
                    </div>
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.65rem;">
                        <div style="background:#ffffff;border:1px solid #e5e7eb;border-radius:8px;padding:0.6rem 0.8rem;">
                            <div style="font-size:0.75rem;color:#6b7280;">Peluang kelas Yes</div>
                            <div style="font-size:1.15rem;font-weight:700;color:#be185d;">{proba * 100:.1f}%</div>
                        </div>
                        <div style="background:#ffffff;border:1px solid #e5e7eb;border-radius:8px;padding:0.6rem 0.8rem;">
                            <div style="font-size:0.75rem;color:#6b7280;">Peluang kelas No</div>
                            <div style="font-size:1.15rem;font-weight:700;color:#065f46;">{(1 - proba) * 100:.1f}%</div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(proba)
            st.caption("Ini adalah perkiraan berdasarkan pola pada data survei, bukan diagnosis.")

            if contrib is not None:
                with st.expander("Faktor yang paling memengaruhi hasil ini (Logistic Regression)"):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top, color="#db2777")
                    st.caption(
                        "Nilai positif mendorong hasil ke Yes, nilai negatif mendorong ke No. "
                        "Nama kolom adalah fitur hasil one-hot encoding, misalnya work_interfere_Often."
                    )

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    with st.container(border=True):
        st.markdown('<div class="part-title">Ringkasan Data &amp; Evaluasi Model</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3, gap="medium")
        c1.metric("Data latih", f"{bundle['shape']['train'][0]:,}")
        c2.metric("Data uji", f"{bundle['shape']['test'][0]:,}")
        c3.metric("Fitur", f"{bundle['shape']['train'][1]:,}")
        st.dataframe(bundle["metrics"].round(4), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="part-title green">Confusion Matrix (Baris = Aktual, Kolom = Prediksi)</div>', unsafe_allow_html=True)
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
                )

    with st.expander("Eksperimen tanpa fitur `work_interfere` & fitur paling berpengaruh"):
        cmp = pd.DataFrame({
            "Accuracy dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Accuracy tanpa WI": bundle["no_wi"]["Accuracy"],
            "F1 dengan WI": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 tanpa WI": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(cmp, use_container_width=True)
        st.caption(
            "Tanpa work_interfere, performa turun cukup besar. Sebagian besar kemampuan prediksi "
            "bersumber dari fitur tersebut, sehingga hasil terbaik perlu ditafsirkan dengan hati-hati."
        )

        st.divider()
        a, b = st.columns(2, gap="medium")
        coef = bundle["coef"]
        with a:
            st.caption("Logistic Regression · koefisien terbesar")
            st.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(), color="#db2777")
        with b:
            st.caption("Random Forest · feature importance")
            st.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values(), color="#059669")

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    with st.container(border=True):
        st.markdown('<div class="part-title">Tentang Proyek</div>', unsafe_allow_html=True)
        st.markdown(
            """
            - **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
            - **Data:** Mental Health in Tech Survey dari Open Sourcing Mental Illness (OSMI), tersedia di Kaggle (1.259 responden, 27 atribut, lisensi CC BY-SA 4.0).
            - **Alur:** Data Acquisition → Data Exploration → Data Cleaning → Transformation dan Feature Engineering → Training → Prediksi → Evaluasi → Deployment.
            - **Model:** Logistic Regression dan Random Forest, dibandingkan dengan baseline (Dummy Classifier).
            """
        )
        st.caption("Sumber data: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with st.container(border=True):
        st.markdown('<div class="part-title green">Keterbatasan</div>', unsafe_allow_html=True)
        st.markdown(
            """
            - Data bersifat *self-reported*, berasal dari survei OSMI (pengisian 2014 sampai awal 2016), dan responden belum tentu mewakili seluruh pekerja industri teknologi.
            - Jumlah data relatif kecil sehingga angka evaluasi dapat berubah pada pembagian data yang berbeda.
            - Hubungan antar-atribut tidak dapat dianggap sebagai hubungan sebab-akibat.
            - Hasil model **bukan diagnosis** dan tidak digunakan untuk memberi label atau mengambil keputusan yang merugikan individu.
            """
        )