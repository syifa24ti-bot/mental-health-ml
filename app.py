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
    layout="centered",  # Centered membuat form lebih fokus, rapi, dan tidak melebar berlebihan
)

# ---------- GAYA VISUAL: MODERN, LAPANG, PINK ROSE & MINT EMERALD ----------
st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

        @keyframes fadeSlide {
            from { opacity: 0; transform: translateY(6px); }
            to { opacity: 1; transform: translateY(0); }
        }

        html, body, [class*="css"] {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #1e293b;
        }

        .stApp {
            background-color: #faf9f6;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 4rem;
            max-width: 880px;
            animation: fadeSlide 0.35s ease-out;
        }

        /* Hero Header Ringkas & Elegan */
        .hero-box {
            background: linear-gradient(135deg, #fff1f5 0%, #ffffff 55%, #ecfdf5 100%);
            border: 1px solid #f5d0e0;
            border-radius: 20px;
            padding: 1.5rem 1.75rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 4px 20px rgba(15, 23, 42, 0.03);
        }

        .badge-wrap {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-bottom: 0.7rem;
        }

        .badge-pink {
            background: #fce7f3;
            color: #9d174d;
            font-size: 0.73rem;
            font-weight: 600;
            padding: 0.2rem 0.7rem;
            border-radius: 999px;
        }

        .badge-green {
            background: #dcfce7;
            color: #166534;
            font-size: 0.73rem;
            font-weight: 600;
            padding: 0.2rem 0.7rem;
            border-radius: 999px;
        }

        .hero-box h1 {
            font-size: 1.45rem;
            font-weight: 700;
            color: #0f172a;
            letter-spacing: -0.02em;
            line-height: 1.3;
            margin: 0 0 0.35rem 0;
        }

        .hero-sub {
            font-size: 0.83rem;
            color: #64748b;
            margin: 0;
        }

        /* Stepper 3 Langkah */
        .stepper-wrap {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.6rem;
            margin-bottom: 1.25rem;
        }

        .step-item {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 0.6rem 0.85rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: #94a3b8;
            text-align: center;
            transition: all 0.2s ease;
        }

        .step-item.active {
            background: #fdf2f8;
            border-color: #f472b6;
            color: #be185d;
            box-shadow: 0 2px 8px rgba(236, 72, 153, 0.08);
        }

        .step-item.done {
            background: #f0fdf4;
            border-color: #86efac;
            color: #15803d;
        }

        /* Section Title di dalam Card */
        .section-title {
            font-size: 0.95rem;
            font-weight: 700;
            color: #0f172a;
            margin: 0 0 0.2rem 0;
        }

        .section-desc {
            font-size: 0.8rem;
            color: #64748b;
            margin: 0 0 1rem 0;
        }

        /* Container Card */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff !important;
            border: 1px solid #eceff3 !important;
            border-radius: 18px !important;
            padding: 0.6rem 0.75rem !important;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.025) !important;
            margin-bottom: 0.75rem;
        }

        label, .stSelectbox label, .stNumberInput label {
            color: #334155 !important;
            font-weight: 500 !important;
            font-size: 0.84rem !important;
        }

        /* Tombol */
        .stButton > button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            font-size: 0.86rem !important;
            padding: 0.55rem 1.1rem !important;
            transition: all 0.18s ease !important;
        }

        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #db2777 0%, #be185d 100%) !important;
            border: none !important;
            color: #ffffff !important;
        }

        .stButton > button[kind="primary"]:hover {
            transform: translateY(-1px);
            box-shadow: 0 6px 16px rgba(219, 39, 119, 0.22) !important;
        }

        /* Result Banner */
        .result-card {
            border-radius: 16px;
            padding: 1.25rem 1.4rem;
            margin-bottom: 1rem;
            border: 1px solid;
        }
        .result-yes {
            background: linear-gradient(135deg, #fdf2f8 0%, #ffffff 100%);
            border-color: #f9a8d4;
        }
        .result-no {
            background: linear-gradient(135deg, #f0fdf4 0%, #ffffff 100%);
            border-color: #86efac;
        }
        .result-tag {
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 0.3rem;
        }
        .result-main {
            font-size: 1.15rem;
            font-weight: 700;
            color: #0f172a;
            margin-bottom: 0.25rem;
        }

        /* Tab Utama */
        div[data-testid="stTabs"] button[role="tab"] {
            font-weight: 600 !important;
            font-size: 0.88rem !important;
            padding: 0.6rem 1rem !important;
        }
        div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
            color: #be185d !important;
            border-bottom-color: #db2777 !important;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #f6f9f7 !important;
            border-right: 1px solid #e2e8f0 !important;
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


@st.cache_resource(show_spinner="Menyiapkan model dari data survei...")
def load_bundle():
    return pl.build_bundle()


bundle = load_bundle()
clean = bundle["clean"]


def default_val(col, fallback):
    modes = clean[col].mode()
    return modes[0] if len(modes) > 0 else fallback


# ---------- SESSION STATE ----------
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


# ---------- HEADER RINGKAS ----------
st.markdown(
    """
    <div class="hero-box">
        <div class="badge-wrap">
            <span class="badge-pink">OSMI Tech Survey</span>
            <span class="badge-green">● Model Aktif</span>
        </div>
        <h1>🧠 Prediksi Kecenderungan Mencari Perawatan Kesehatan Mental</h1>
        <p class="hero-sub">
            Syifa Nasywa Azzahra · 2455301186 · 3 TI E · Politeknik Caltex Riau
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("### ⚙️ Pengaturan Model")
    model_name = st.radio(
        "Algoritma klasifikasi",
        ["Logistic Regression", "Random Forest"],
        index=0,
        help="Logistic Regression memiliki F1-Score tertinggi pada data uji.",
    )
    st.divider()
    st.info(
        "**Catatan Edukasi:**\n\n"
        "Aplikasi ini adalah proyek pembelajaran *machine learning* berbasis data survei, "
        "**bukan alat diagnosis medis**."
    )

# ---------- TAB UTAMA ----------
tab1, tab2, tab3 = st.tabs([
    "🎯 Simulasi Prediksi",
    "📊 Evaluasi Model",
    "📘 Tentang Proyek",
])

# ==================== TAB 1: PREDIKSI (3-STEP WIZARD RINGAN) ====================
with tab1:
    fi = st.session_state.form_inputs
    step = st.session_state.wizard_step

    def step_cls(target):
        if step == target:
            return "step-item active"
        elif step > target:
            return "step-item done"
        return "step-item"

    st.markdown(
        f"""
        <div class="stepper-wrap">
            <div class="{step_cls(1)}">1. Profil &amp; Riwayat</div>
            <div class="{step_cls(2)}">2. Lingkungan Kerja</div>
            <div class="{step_cls(3)}">3. Keterbukaan &amp; Hasil</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    yn_opts = ["No", "Yes"]
    ynd_opts = ["Yes", "No", "Don't know"]
    ymn_opts = ["Yes", "No", "Maybe"]
    ysn_opts = ["Yes", "No", "Some of them"]

    # --- LANGKAH 1: PROFIL & RIWAYAT (6 Input - Grid 2 Kolom Lapang) ---
    if step == 1:
        with st.container(border=True):
            st.markdown('<div class="section-title">Profil Dasar &amp; Riwayat Utama</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-desc">Informasi demografi singkat dan faktor riwayat yang paling berpengaruh.</div>', unsafe_allow_html=True)

            g_opts = ["Male", "Female", "Other"]
            cg_opts = ["United States", "United Kingdom", "Canada", "Germany", "Other"]
            wi_opts = ["Never", "Rarely", "Sometimes", "Often", "Unknown"]

            c1, c2 = st.columns(2, gap="large")
            fi["Age"] = c1.number_input(
                "Usia (tahun)",
                min_value=18,
                max_value=80,
                value=int(fi["Age"]) if 18 <= int(fi["Age"]) <= 80 else 30,
            )
            fi["Gender"] = c2.selectbox("Gender", g_opts, index=safe_index(g_opts, fi["Gender"]), format_func=tr)

            c3, c4 = st.columns(2, gap="large")
            fi["Country_group"] = c3.selectbox("Negara tempat tinggal", cg_opts, index=safe_index(cg_opts, fi["Country_group"]), format_func=tr)
            fi["family_history"] = c4.selectbox("Riwayat kesehatan mental di keluarga?", yn_opts, index=safe_index(yn_opts, fi["family_history"]), format_func=tr)

            c5, c6 = st.columns(2, gap="large")
            fi["work_interfere"] = c5.selectbox(
                "Seberapa sering mengganggu pekerjaan?",
                wi_opts,
                index=safe_index(wi_opts, fi["work_interfere"]),
                format_func=tr,
                help="Fitur paling dominan dalam memengaruhi hasil prediksi.",
            )
            fi["obs_consequence"] = c6.selectbox("Pernah melihat dampak negatif pada rekan?", yn_opts, index=safe_index(yn_opts, fi["obs_consequence"]), format_func=tr)

        _, next_col = st.columns([2.2, 1])
        if next_col.button("Lanjut ke Langkah 2 →", type="primary", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()

    # --- LANGKAH 2: LINGKUNGAN KERJA (10 Input - Grid 2 Kolom Lapang) ---
    elif step == 2:
        with st.container(border=True):
            st.markdown('<div class="section-title">Lingkungan &amp; Dukungan Perusahaan</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-desc">Kondisi tempat kerja serta fasilitas kesehatan mental yang disediakan perusahaan.</div>', unsafe_allow_html=True)

            emp_opts = ["1-5", "6-25", "26-100", "100-500", "500-1000", "More than 1000"]
            co_opts = ["Yes", "No", "Not sure"]
            lv_opts = ["Very easy", "Somewhat easy", "Somewhat difficult", "Very difficult", "Don't know"]

            e1, e2 = st.columns(2, gap="large")
            fi["no_employees"] = e1.selectbox("Jumlah karyawan perusahaan", emp_opts, index=safe_index(emp_opts, fi["no_employees"]), format_func=tr)
            fi["tech_company"] = e2.selectbox("Perusahaan bidang teknologi?", yn_opts, index=safe_index(yn_opts, fi["tech_company"]), format_func=tr)

            e3, e4 = st.columns(2, gap="large")
            fi["self_employed"] = e3.selectbox("Bekerja mandiri (self-employed)?", yn_opts, index=safe_index(yn_opts, fi["self_employed"]), format_func=tr)
            fi["remote_work"] = e4.selectbox("Bekerja jarak jauh (remote)?", yn_opts, index=safe_index(yn_opts, fi["remote_work"]), format_func=tr)

            e5, e6 = st.columns(2, gap="large")
            fi["benefits"] = e5.selectbox("Ada manfaat kesehatan mental?", ynd_opts, index=safe_index(ynd_opts, fi["benefits"]), format_func=tr)
            fi["care_options"] = e6.selectbox("Tahu opsi perawatan yang tersedia?", co_opts, index=safe_index(co_opts, fi["care_options"]), format_func=tr)

            e7, e8 = st.columns(2, gap="large")
            fi["wellness_program"] = e7.selectbox("Ada program wellness perusahaan?", ynd_opts, index=safe_index(ynd_opts, fi["wellness_program"]), format_func=tr)
            fi["seek_help"] = e8.selectbox("Ada informasi sumber bantuan?", ynd_opts, index=safe_index(ynd_opts, fi["seek_help"]), format_func=tr)

            e9, e10 = st.columns(2, gap="large")
            fi["anonymity"] = e9.selectbox("Anonimitas terjaga saat melapor?", ynd_opts, index=safe_index(ynd_opts, fi["anonymity"]), format_func=tr)
            fi["leave"] = e10.selectbox("Kemudahan mengajukan cuti mental", lv_opts, index=safe_index(lv_opts, fi["leave"]), format_func=tr)

        b_col, _, n_col = st.columns([1, 1.2, 1])
        if b_col.button("← Kembali", use_container_width=True):
            st.session_state.wizard_step = 1
            st.rerun()
        if n_col.button("Lanjut ke Langkah 3 →", type="primary", use_container_width=True):
            st.session_state.wizard_step = 3
            st.rerun()

    # --- LANGKAH 3: KETERBUKAAN & PREDIKSI (7 Input - Grid 2 Kolom Lapang) ---
    else:
        with st.container(border=True):
            st.markdown('<div class="section-title">Keterbukaan &amp; Persepsi Sosial</div>', unsafe_allow_html=True)
            st.markdown('<div class="section-desc">Pandangan pribadi mengenai kenyamanan berdiskusi soal kesehatan mental di kantor.</div>', unsafe_allow_html=True)

            mvp_opts = ["Yes", "No", "Don't know"]

            o1, o2 = st.columns(2, gap="large")
            fi["coworkers"] = o1.selectbox("Nyaman berdiskusi dengan rekan kerja?", ysn_opts, index=safe_index(ysn_opts, fi["coworkers"]), format_func=tr)
            fi["supervisor"] = o2.selectbox("Nyaman berdiskusi dengan atasan?", ysn_opts, index=safe_index(ysn_opts, fi["supervisor"]), format_func=tr)

            o3, o4 = st.columns(2, gap="large")
            fi["mental_health_consequence"] = o3.selectbox("Bahas kesehatan mental berdampak buruk?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_consequence"]), format_func=tr)
            fi["phys_health_consequence"] = o4.selectbox("Bahas kesehatan fisik berdampak buruk?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_consequence"]), format_func=tr)

            o5, o6 = st.columns(2, gap="large")
            fi["mental_health_interview"] = o5.selectbox("Bahas kesehatan mental saat wawancara?", ymn_opts, index=safe_index(ymn_opts, fi["mental_health_interview"]), format_func=tr)
            fi["phys_health_interview"] = o6.selectbox("Bahas kesehatan fisik saat wawancara?", ymn_opts, index=safe_index(ymn_opts, fi["phys_health_interview"]), format_func=tr)

            fi["mental_vs_physical"] = st.selectbox(
                "Apakah perusahaan menganggap kesehatan mental sepenting kesehatan fisik?",
                mvp_opts,
                index=safe_index(mvp_opts, fi["mental_vs_physical"]),
                format_func=tr,
            )

        b_col, _, p_col = st.columns([1, 0.8, 1.4])
        if b_col.button("← Kembali", use_container_width=True):
            st.session_state.wizard_step = 2
            st.rerun()
        if p_col.button("✨ Hitung Prediksi", type="primary", use_container_width=True):
            proba, contrib = pl.predict_one(bundle, model_name, dict(fi))
            st.session_state.pred_result = {
                "proba": float(proba),
                "contrib": contrib,
                "model_name": model_name,
            }

        # --- KARTU HASIL PREDIKSI ---
        if st.session_state.pred_result is not None:
            res = st.session_state.pred_result
            proba = res["proba"]
            contrib = res["contrib"]
            used_model = res["model_name"]
            is_yes = proba >= 0.5

            card_cls = "result-yes" if is_yes else "result-no"
            tag_color = "#be185d" if is_yes else "#15803d"
            headline = (
                "Cenderung PERNAH mencari perawatan (Yes)"
                if is_yes
                else "Cenderung BELUM pernah mencari perawatan (No)"
            )

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown(
                f"""
                <div class="result-card {card_cls}">
                    <div class="result-tag" style="color: {tag_color};">Hasil Klasifikasi · {used_model}</div>
                    <div class="result-main">{headline}</div>
                    <div style="font-size: 0.84rem; color: #475569;">
                        Probabilitas kelas <strong>Yes: {proba * 100:.1f}%</strong> &nbsp;|&nbsp;
                        Probabilitas kelas <strong>No: {(1 - proba) * 100:.1f}%</strong>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(proba)

            if contrib is not None:
                with st.expander("🔍 Lihat 8 faktor yang paling memengaruhi hasil ini"):
                    top = contrib.head(8).sort_values()
                    st.bar_chart(top, color="#db2777")
                    st.caption("Nilai positif mendorong ke arah 'Yes'; nilai negatif mendorong ke arah 'No'.")

# ==================== TAB 2: PERFORMA MODEL ====================
with tab2:
    with st.container(border=True):
        st.markdown('<div class="section-title">Ringkasan Dataset &amp; Metrik Evaluasi</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-desc">Perbandingan performa model pada pembagian data latih dan uji (80:20).</div>', unsafe_allow_html=True)

        c1, c2, c3 = st.columns(3, gap="medium")
        c1.metric("Data Latih", f"{bundle['shape']['train'][0]:,}")
        c2.metric("Data Uji", f"{bundle['shape']['test'][0]:,}")
        c3.metric("Total Fitur", f"{bundle['shape']['train'][1]:,}")

        st.markdown("<br>", unsafe_allow_html=True)
        st.dataframe(bundle["metrics"].round(4), use_container_width=True)

    with st.container(border=True):
        st.markdown('<div class="section-title">Confusion Matrix</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-desc">Baris menunjukkan label aktual dan kolom menunjukkan hasil prediksi model.</div>', unsafe_allow_html=True)

        cols = st.columns(3, gap="medium")
        for col, (name, cm) in zip(cols, bundle["cms"].items()):
            with col:
                st.caption(f"**{name}**")
                st.dataframe(
                    pd.DataFrame(
                        cm,
                        index=["Aktual No", "Aktual Yes"],
                        columns=["Pred No", "Pred Yes"],
                    ),
                    use_container_width=True,
                )

    with st.expander("🧪 Analisis Lanjutan: Dampak Fitur `work_interfere` & Feature Importance"):
        st.markdown("**Eksperimen Tanpa Fitur `work_interfere`**")
        cmp = pd.DataFrame({
            "Acc (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "Accuracy"],
            "Acc (Tanpa WI)": bundle["no_wi"]["Accuracy"],
            "F1 (Dengan WI)": bundle["metrics"].loc[bundle["no_wi"].index, "F1-Score"],
            "F1 (Tanpa WI)": bundle["no_wi"]["F1-Score"],
        }).round(4)
        st.dataframe(cmp, use_container_width=True)

        st.divider()
        a, b = st.columns(2, gap="large")
        coef = bundle["coef"]
        with a:
            st.caption("**Top 10 Koefisien Logistic Regression**")
            st.bar_chart(coef.reindex(coef.abs().sort_values(ascending=False).index).head(10).sort_values(), color="#db2777")
        with b:
            st.caption("**Top 10 Feature Importance Random Forest**")
            st.bar_chart(bundle["imp"].sort_values(ascending=False).head(10).sort_values(), color="#10b981")

# ==================== TAB 3: TENTANG PROYEK ====================
with tab3:
    with st.container(border=True):
        st.markdown('<div class="section-title">Ringkasan Proyek</div>', unsafe_allow_html=True)
        st.markdown(
            """
- **Tujuan:** Memprediksi kecenderungan pekerja industri teknologi mencari perawatan kesehatan mental (`treatment`: Yes / No).
- **Dataset:** *Mental Health in Tech Survey (OSMI)* — 1.259 responden, 27 atribut (lisensi CC BY-SA 4.0).
- **Alur Pemrosesan:** Data Acquisition → Exploration → Cleaning → Feature Engineering → Training → Evaluasi → Deployment.
- **Algoritma:** Logistic Regression dan Random Forest dibandingkan terhadap baseline Dummy Classifier.
            """
        )
        st.caption("Sumber dataset: https://www.kaggle.com/datasets/osmi/mental-health-in-tech-survey")

    with st.container(border=True):
        st.markdown('<div class="section-title">Batasan Model &amp; Data</div>', unsafe_allow_html=True)
        st.markdown(
            """
- Data bersifat *self-reported* dari survei OSMI (2014–2016) sehingga belum tentu mewakili seluruh populasi pekerja teknologi saat ini.
- Ukuran sampel relatif kecil sehingga metrik evaluasi dapat sedikit bervariasi pada pembagian data yang berbeda.
- Hubungan antar-variabel bersifat korelasional pada data survei, bukan hubungan sebab-akibat maupun diagnosis medis.
            """
        )